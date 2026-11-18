"""Outbound port contract for the Black-Box Code Contract dependency graph (FalkorDB)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from src.domain.entities.code_contract import FileContract


@runtime_checkable
class IGraphStore(Protocol):
    """Port interface for persisting and querying 1-Hop file dependency contracts."""

    async def upsert_contract(
        self,
        contract: FileContract,
        dependencies: Sequence[str],
    ) -> None:
        """Upserts a FileContract node and its directed DEPENDS_ON edges."""
        ...

    async def get_contract(self, file_path: str) -> FileContract | None:
        """Retrieves the stored FileContract for an exact workspace file_path."""
        ...

    async def get_one_hop_dependencies(self, file_path: str) -> list[FileContract]:
        """Returns Black-Box FileContracts for all direct (1-Hop) dependencies of file_path."""
        ...

    async def delete_file(self, file_path: str) -> None:
        """Removes a file node and its incident dependency edges from the graph."""
        ...
