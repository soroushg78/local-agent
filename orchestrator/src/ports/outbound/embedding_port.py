"""Outbound port contracts for CPU/ONNX Embedding and Cross-Encoder Reranking (Infinity)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from src.domain.entities.doc_chunk import DocChunk


@runtime_checkable
class IEmbeddingProvider(Protocol):
    """Port interface for converting text documents and queries into dense float vectors."""

    async def embed_texts(self, texts: Sequence[str]) -> list[list[float]]:
        """Generates dense embedding vectors for a batch of text passages."""
        ...

    async def embed_query(self, query: str) -> list[float]:
        """Generates a single dense embedding vector for a search query."""
        ...


@runtime_checkable
class IRerankerProvider(Protocol):
    """Port interface for second-stage cross-encoder relevance scoring."""

    async def rerank(
        self,
        query: str,
        chunks: Sequence[DocChunk],
        top_k: int = 3,
    ) -> list[DocChunk]:
        """Scores candidate DocChunks against query and returns top_k sorted descending."""
        ...
