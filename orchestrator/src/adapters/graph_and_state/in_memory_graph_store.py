"""In-memory fallback graph store implementing IGraphStore."""

from __future__ import annotations

from collections.abc import Sequence

from src.adapters.graph_and_state.contract_serializer import (
    deserialize_contract,
    serialize_contract,
)
from src.domain.entities.code_contract import FileContract
from src.ports.outbound.graph_store_port import IGraphStore


class InMemoryGraphStore(IGraphStore):
    """In-memory graph store replicating openCypher graph semantics."""

    def __init__(self) -> None:
        self._nodes: dict[str, str | None] = {}
        self._deps: dict[str, set[str]] = {}
        self._dependents: dict[str, set[str]] = {}

    async def upsert_contract(
        self,
        contract: FileContract,
        dependencies: Sequence[str],
    ) -> None:
        """Stores node contract JSON and updates directed DEPENDS_ON edges."""
        path = contract.file_path
        self._nodes[path] = serialize_contract(contract)

        old_deps = self._deps.get(path, set())
        for old_dep in old_deps:
            if old_dep in self._dependents:
                self._dependents[old_dep].discard(path)

        new_deps = set(dependencies)
        self._deps[path] = new_deps
        for dep in new_deps:
            if dep not in self._nodes:
                self._nodes[dep] = None
            if dep not in self._dependents:
                self._dependents[dep] = set()
            self._dependents[dep].add(path)

    async def get_contract(self, file_path: str) -> FileContract | None:
        """Retrieves and deserializes the contract for an exact file path."""
        raw_json = self._nodes.get(file_path)
        if raw_json is None:
            return None
        return deserialize_contract(raw_json)

    async def get_one_hop_dependencies(self, file_path: str) -> list[FileContract]:
        """Returns contracts of all direct 1-hop dependencies that have contracts."""
        deps = self._deps.get(file_path, set())
        results: list[FileContract] = []
        for dep in sorted(deps):
            raw_json = self._nodes.get(dep)
            if raw_json is not None:
                results.append(deserialize_contract(raw_json))
        return results

    async def delete_file(self, file_path: str) -> None:
        """Removes the file node and all incoming/outgoing edges (DETACH DELETE)."""
        self._nodes.pop(file_path, None)

        out_deps = self._deps.pop(file_path, set())
        for dep in out_deps:
            if dep in self._dependents:
                self._dependents[dep].discard(file_path)

        in_callers = self._dependents.pop(file_path, set())
        for caller in in_callers:
            if caller in self._deps:
                self._deps[caller].discard(file_path)
