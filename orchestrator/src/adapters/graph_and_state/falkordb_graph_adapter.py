"""FalkorDB Graph Adapter with seamless in-memory fallback."""

from __future__ import annotations

import asyncio
import logging
from collections.abc import Sequence
from typing import Any, cast

from falkordb import FalkorDB, Graph  # type: ignore[import-untyped]

from src.adapters.graph_and_state.contract_serializer import (
    deserialize_contract,
    serialize_contract,
)
from src.adapters.graph_and_state.in_memory_graph_store import InMemoryGraphStore
from src.domain.entities.code_contract import FileContract
from src.ports.outbound.graph_store_port import IGraphStore

logger = logging.getLogger(__name__)


class FalkorDBGraphAdapter(IGraphStore):
    """FalkorDB graph store with openCypher queries and offline in-memory fallback."""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 6379,
        graph_name: str = "symphonic_code_graph",
        in_memory: bool = False,
        auto_fallback: bool = True,
        socket_timeout: float = 1.0,
        client: FalkorDB | None = None,
    ) -> None:
        self._host = host
        self._port = port
        self._graph_name = graph_name
        self._in_memory = in_memory
        self._auto_fallback = auto_fallback
        self._socket_timeout = socket_timeout
        self._fallback = InMemoryGraphStore()
        self._graph: Graph | None = None

        if not self._in_memory:
            self._init_connection(client)

    def _init_connection(self, client: FalkorDB | None) -> None:
        try:
            falkor = client or FalkorDB(
                host=self._host,
                port=self._port,
                socket_connect_timeout=self._socket_timeout,
                socket_timeout=self._socket_timeout,
            )
            self._graph = falkor.select_graph(self._graph_name)
        except Exception as exc:
            if self._auto_fallback:
                logger.warning("FalkorDB offline (%s); using in-memory graph store.", exc)
                self._in_memory = True
            else:
                raise

    @property
    def is_in_memory(self) -> bool:
        """Indicates if the adapter is running in fallback in-memory mode."""
        return self._in_memory

    async def _execute_query(
        self,
        cypher: str,
        params: dict[str, Any] | None = None,
    ) -> list[list[Any]] | None:
        if self._in_memory or self._graph is None:
            return None
        try:
            res = await asyncio.to_thread(self._graph.query, cypher, params)
            return cast(list[list[Any]], res.result_set)
        except Exception as exc:
            if self._auto_fallback:
                logger.warning("FalkorDB query error (%s); falling back to in-memory store.", exc)
                self._in_memory = True
                return None
            raise

    async def upsert_contract(
        self,
        contract: FileContract,
        dependencies: Sequence[str],
    ) -> None:
        """Upserts a FileContract node and its directed DEPENDS_ON edges."""
        await self._fallback.upsert_contract(contract, dependencies)
        if not self._in_memory and self._graph is not None:
            c_json = serialize_contract(contract)
            q1 = (
                "MERGE (f:File {path: $file_path}) "
                "SET f.language = $language, "
                "    f.content_hash = $content_hash, "
                "    f.file_docblock = $file_docblock, "
                "    f.contract_json = $contract_json "
                "WITH f "
                "OPTIONAL MATCH (f)-[r:DEPENDS_ON]->() "
                "DELETE r"
            )
            p1 = {
                "file_path": contract.file_path,
                "language": contract.language,
                "content_hash": contract.content_hash,
                "file_docblock": contract.file_docblock,
                "contract_json": c_json,
            }
            await self._execute_query(q1, p1)
            if dependencies:
                q2 = (
                    "UNWIND $dependencies AS dep_path "
                    "MATCH (f:File {path: $file_path}) "
                    "MERGE (dep:File {path: dep_path}) "
                    "MERGE (f)-[:DEPENDS_ON]->(dep)"
                )
                p2 = {
                    "file_path": contract.file_path,
                    "dependencies": list(dependencies),
                }
                await self._execute_query(q2, p2)

    async def get_contract(self, file_path: str) -> FileContract | None:
        """Retrieves the stored FileContract for an exact workspace file_path."""
        if self._in_memory or self._graph is None:
            return await self._fallback.get_contract(file_path)
        cypher = "MATCH (f:File {path: $file_path}) RETURN f.contract_json"
        rows = await self._execute_query(cypher, {"file_path": file_path})
        if rows is None:
            return await self._fallback.get_contract(file_path)
        if not rows or rows[0][0] is None:
            return None
        return deserialize_contract(cast(str, rows[0][0]))

    async def get_one_hop_dependencies(self, file_path: str) -> list[FileContract]:
        """Returns Black-Box FileContracts for all direct 1-Hop dependencies."""
        if self._in_memory or self._graph is None:
            return await self._fallback.get_one_hop_dependencies(file_path)
        cypher = (
            "MATCH (f:File {path: $file_path})-[:DEPENDS_ON]->(dep:File) "
            "WHERE dep.contract_json IS NOT NULL "
            "RETURN dep.contract_json"
        )
        rows = await self._execute_query(cypher, {"file_path": file_path})
        if rows is None:
            return await self._fallback.get_one_hop_dependencies(file_path)
        results: list[FileContract] = []
        for row in rows:
            if row and row[0]:
                results.append(deserialize_contract(cast(str, row[0])))
        return results

    async def delete_file(self, file_path: str) -> None:
        """Removes a file node and its incident dependency edges from the graph."""
        await self._fallback.delete_file(file_path)
        if not self._in_memory and self._graph is not None:
            cypher = "MATCH (f:File {path: $file_path}) DETACH DELETE f"
            await self._execute_query(cypher, {"file_path": file_path})
