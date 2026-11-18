"""Outbound port contract for Dense + Sparse Hybrid Vector storage (e.g., Qdrant)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack


@runtime_checkable
class IVectorStore(Protocol):
    """Port interface for storing and retrieving technical documentation chunks."""

    async def upsert_chunks(
        self,
        chunks: Sequence[DocChunk],
        embeddings: Sequence[Sequence[float]],
    ) -> int:
        """Upserts chunks with their dense embeddings and returns count persisted."""
        ...

    async def hybrid_search(
        self,
        *,
        query_text: str,
        query_vector: Sequence[float],
        stacks: Sequence[TechStack] | None = None,
        limit: int = 15,
    ) -> list[DocChunk]:
        """Executes Dense + Sparse hybrid search filtered by optional TechStacks."""
        ...

    async def delete_by_source(self, source_path: str) -> int:
        """Deletes all chunks originating from source_path and returns deleted count."""
        ...
