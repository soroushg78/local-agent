"""Qdrant vector store adapter implementing IVectorStore with in-memory fallback."""

from __future__ import annotations

import logging
from collections.abc import Sequence
from typing import Any

from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack
from src.ports.outbound.vector_store_port import IVectorStore

logger = logging.getLogger(__name__)


def _cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Computes cosine similarity between two float vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return float(dot / (na * nb)) if na > 0.0 and nb > 0.0 else 0.0


class QdrantAdapter(IVectorStore):
    """Vector database adapter for Qdrant with resilient local fallback."""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 6333,
        collection_name: str = "symphonic_docs",
        in_memory: bool = False,
    ) -> None:
        self._host = host
        self._port = port
        self._collection_name = collection_name
        self._in_memory = in_memory
        self._mem_store: dict[str, tuple[DocChunk, list[float]]] = {}
        self._client: Any = None

    async def _get_client(self) -> Any:
        if self._in_memory:
            return None
        if self._client is None:
            try:
                from qdrant_client import AsyncQdrantClient, models

                client = AsyncQdrantClient(host=self._host, port=self._port, timeout=5)
                collections = await client.get_collections()
                names = [c.name for c in collections.collections]
                if self._collection_name not in names:
                    await client.create_collection(
                        collection_name=self._collection_name,
                        vectors_config=models.VectorParams(
                            size=384,
                            distance=models.Distance.COSINE,
                        ),
                    )
                self._client = client
            except Exception as exc:
                logger.warning("Qdrant unavailable (%s); using in-memory vector store.", exc)
                self._in_memory = True
                self._client = None
        return self._client

    async def upsert_chunks(
        self,
        chunks: Sequence[DocChunk],
        embeddings: Sequence[Sequence[float]],
    ) -> int:
        """Upserts chunks with dense embeddings into Qdrant or memory."""
        if not chunks:
            return 0
        client = await self._get_client()
        if client is not None:
            from qdrant_client import models

            points = [
                models.PointStruct(
                    id=i if chunk.chunk_id.isdigit() else abs(hash(chunk.chunk_id)),
                    vector=list(emb),
                    payload={
                        "chunk_id": chunk.chunk_id,
                        "content": chunk.content,
                        "source_path": chunk.source_path,
                        "stack": chunk.stack.value,
                        "heading": chunk.heading,
                        "metadata": list(chunk.metadata),
                    },
                )
                for i, (chunk, emb) in enumerate(zip(chunks, embeddings))
            ]
            await client.upsert(collection_name=self._collection_name, points=points)
            return len(chunks)

        for chunk, emb in zip(chunks, embeddings):
            self._mem_store[chunk.chunk_id] = (chunk, list(emb))
        return len(chunks)

    async def hybrid_search(
        self,
        *,
        query_text: str,
        query_vector: Sequence[float],
        stacks: Sequence[TechStack] | None = None,
        limit: int = 15,
    ) -> list[DocChunk]:
        """Searches vector space filtered by target tech stacks."""
        client = await self._get_client()
        stack_vals = {s.value for s in stacks} if stacks else set()

        if client is not None:
            from qdrant_client import models

            filter_cond = None
            if stack_vals:
                filter_cond = models.Filter(
                    should=[
                        models.FieldCondition(
                            key="stack",
                            match=models.MatchValue(value=v),
                        )
                        for v in stack_vals
                    ]
                )
            if hasattr(client, "query_points"):
                res = await client.query_points(
                    collection_name=self._collection_name,
                    query=list(query_vector),
                    query_filter=filter_cond,
                    limit=limit,
                )
                results = res.points
            else:
                results = await client.search(
                    collection_name=self._collection_name,
                    query_vector=list(query_vector),
                    query_filter=filter_cond,
                    limit=limit,
                )
            out: list[DocChunk] = []
            for hit in results:
                p = hit.payload or {}
                st = TechStack(p.get("stack", TechStack.UNKNOWN.value))
                meta_raw = p.get("metadata", [])
                meta = tuple((k, v) for k, v in meta_raw) if isinstance(meta_raw, list) else ()
                out.append(
                    DocChunk(
                        chunk_id=str(p.get("chunk_id", str(hit.id))),
                        content=str(p.get("content", "")),
                        source_path=str(p.get("source_path", "")),
                        stack=st,
                        heading=str(p.get("heading", "")),
                        dense_score=float(hit.score),
                        metadata=meta,
                    )
                )
            return out

        scored: list[tuple[float, DocChunk]] = []
        for chunk, emb in self._mem_store.values():
            if stack_vals and chunk.stack.value not in stack_vals:
                continue
            dense = _cosine(query_vector, emb)
            bonus = 0.1 if query_text.lower() in chunk.content.lower() else 0.0
            score = dense + bonus
            scored.append((score, chunk))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [
            DocChunk(
                chunk_id=c.chunk_id,
                content=c.content,
                source_path=c.source_path,
                stack=c.stack,
                heading=c.heading,
                dense_score=sc,
                metadata=c.metadata,
            )
            for sc, c in scored[:limit]
        ]

    async def delete_by_source(self, source_path: str) -> int:
        """Deletes all chunks originating from a specific source file path."""
        client = await self._get_client()
        if client is not None:
            from qdrant_client import models

            flt = models.Filter(
                must=[models.FieldCondition(key="source_path", match=models.MatchValue(value=source_path))]
            )
            await client.delete(collection_name=self._collection_name, points_selector=flt)
            return 1

        to_del = [cid for cid, (c, _) in self._mem_store.items() if c.source_path == source_path]
        for cid in to_del:
            del self._mem_store[cid]
        return len(to_del)
