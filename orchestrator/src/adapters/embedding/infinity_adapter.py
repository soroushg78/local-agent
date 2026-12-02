"""Infinity CPU Embedding and Cross-Encoder Reranker adapter."""

from __future__ import annotations

import hashlib
import logging
from collections.abc import Sequence

import httpx

from src.domain.entities.doc_chunk import DocChunk
from src.ports.outbound.embedding_port import IEmbeddingProvider, IRerankerProvider

logger = logging.getLogger(__name__)


def _pseudo_embed(text: str, dim: int = 384) -> list[float]:
    """Generates a deterministic L2-normalized 384-d vector from text tokens."""
    vec = [0.0] * dim
    words = text.lower().split()
    if not words:
        return vec
    for word in words:
        digest = hashlib.sha256(word.encode("utf-8")).digest()
        idx = int.from_bytes(digest[:2], "little") % dim
        sign = 1.0 if digest[2] % 2 == 0 else -1.0
        vec[idx] += sign
    norm = sum(x * x for x in vec) ** 0.5
    return [x / norm for x in vec] if norm > 0.0 else vec


class InfinityAdapter(IEmbeddingProvider, IRerankerProvider):
    """Adapter connecting to michaelf34/infinity for CPU embedding & reranking."""

    def __init__(
        self,
        base_url: str = "http://localhost:7997",
        embed_model: str = "BAAI/bge-small-en-v1.5",
        rerank_model: str = "BAAI/bge-reranker-base",
        timeout_seconds: float = 30.0,
        in_memory: bool = False,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._embed_model = embed_model
        self._rerank_model = rerank_model
        self._timeout = timeout_seconds
        self._in_memory = in_memory

    async def embed_texts(self, texts: Sequence[str]) -> list[list[float]]:
        """Generates dense embeddings for a batch of text passages."""
        if not texts:
            return []
        if not self._in_memory:
            try:
                async with httpx.AsyncClient(timeout=self._timeout) as client:
                    resp = await client.post(
                        f"{self._base_url}/embeddings",
                        json={"model": self._embed_model, "input": list(texts)},
                    )
                    if resp.status_code == 200:
                        payload = resp.json()
                        return [item["embedding"] for item in payload.get("data", [])]
            except Exception as exc:
                logger.warning("Infinity /embeddings failed (%s); using fallback.", exc)

        return [_pseudo_embed(t) for t in texts]

    async def embed_query(self, query: str) -> list[float]:
        """Generates a single dense embedding vector for a search query."""
        results = await self.embed_texts([query])
        return results[0] if results else _pseudo_embed(query)

    async def rerank(
        self,
        query: str,
        chunks: Sequence[DocChunk],
        top_k: int = 3,
    ) -> list[DocChunk]:
        """Cross-encoder reranks chunks against query and returns top_k."""
        if not chunks:
            return []

        if not self._in_memory:
            try:
                docs = [c.content for c in chunks]
                async with httpx.AsyncClient(timeout=self._timeout) as client:
                    resp = await client.post(
                        f"{self._base_url}/rerank",
                        json={
                            "model": self._rerank_model,
                            "query": query,
                            "documents": docs,
                            "top_n": top_k,
                        },
                    )
                    if resp.status_code == 200:
                        data = resp.json().get("results", [])
                        reranked: list[DocChunk] = []
                        for item in data:
                            idx = int(item["index"])
                            score = float(item["relevance_score"])
                            reranked.append(chunks[idx].with_rerank_score(score))
                        return reranked
            except Exception as exc:
                logger.warning("Infinity /rerank failed (%s); using fallback.", exc)

        scored: list[tuple[float, DocChunk]] = []
        q_tokens = [w for w in query.lower().split() if len(w) > 1]
        for chunk in chunks:
            c_text = chunk.content.lower()
            c_tokens = set(c_text.split())
            if not q_tokens:
                recall = 0.0
            else:
                matched = sum(1 for w in q_tokens if any(w in cw or cw in w for cw in c_tokens))
                recall = matched / len(q_tokens)

            phrase_bonus = 0.25 if query.lower() in c_text else 0.0
            heading_bonus = (
                0.15
                if chunk.heading and any(w in chunk.heading.lower() for w in q_tokens)
                else 0.0
            )
            dense_contrib = max(0.0, chunk.dense_score) * 0.2
            base = recall * 0.65 + phrase_bonus + heading_bonus + dense_contrib
            score = min(1.0, max(0.0, base))
            scored.append((score, chunk.with_rerank_score(score)))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [c for _, c in scored[:top_k]]
