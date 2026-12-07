"""Stage 7: Two-Stage Hybrid RAG Retrieval Stage (Qdrant + Infinity)."""

from __future__ import annotations

import logging
from collections.abc import Sequence

from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.embedding_port import IEmbeddingProvider, IRerankerProvider
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent
from src.ports.outbound.vector_store_port import IVectorStore

logger = logging.getLogger(__name__)


class HybridRagRetrievalStage(IPipelineStage):
    """Stage 7: Dense+Sparse vector search in Qdrant followed by CPU cross-encoder reranking."""

    def __init__(
        self,
        vector_store: IVectorStore,
        embedding_provider: IEmbeddingProvider,
        reranker_provider: IRerankerProvider,
        telemetry_sink: ITelemetrySink | None = None,
        candidate_limit: int = 25,
        top_k: int = 3,
        min_score: float = 0.75,
    ) -> None:
        self._vector_store = vector_store
        self._embedding_provider = embedding_provider
        self._reranker_provider = reranker_provider
        self._telemetry_sink = telemetry_sink
        self._candidate_limit = candidate_limit
        self._top_k = top_k
        self._min_score = min_score

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage."""
        return "Stage 7: HybridRagRetriever"

    async def execute(self, context: ContextT) -> ContextT:
        """Enriches context.rag_chunks with top reranked chunks exceeding threshold."""
        query_text = context.transpiled_prompt.strip() or context.raw_user_prompt.strip()
        if not query_text:
            return context

        specific_stacks = [s for s in context.active_stacks if s != TechStack.UNKNOWN]
        if not specific_stacks and not context.target_files:
            context.rag_chunks = []
            return context

        query_vector = await self._embedding_provider.embed_query(query_text)
        candidates = await self._vector_store.hybrid_search(
            query_text=query_text,
            query_vector=query_vector,
            stacks=specific_stacks,
            limit=self._candidate_limit,
        )

        selected_chunks: list[DocChunk] = []
        if candidates:
            reranked = await self._reranker_provider.rerank(
                query=query_text,
                chunks=candidates,
                top_k=self._top_k,
            )
            selected_chunks = [c for c in reranked if c.passes_threshold(self._min_score)]

        context.rag_chunks = selected_chunks

        if self._telemetry_sink is not None:
            await self._telemetry_sink.emit(
                TelemetryEvent(
                    event_type="RAG_RETRIEVAL_COMPLETED",
                    session_id=context.session_id,
                    stage_name=self.stage_name,
                    payload={
                        "candidates_count": len(candidates),
                        "selected_count": len(selected_chunks),
                        "chunk_ids": [c.chunk_id for c in selected_chunks],
                    },
                )
            )

        logger.debug(
            "Stage 7: %d candidates -> %d chunks exceeding threshold %.2f",
            len(candidates),
            len(selected_chunks),
            self._min_score,
        )
        return context
