"""Integration and unit tests for Phase 8 DocIngestionService and HybridRagRetrievalStage."""

import tempfile
from pathlib import Path
import pytest
from unittest.mock import AsyncMock

from src.adapters.embedding.infinity_adapter import InfinityAdapter
from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.adapters.vector.qdrant_adapter import QdrantAdapter
from src.application.context.pipeline_context import PipelineContext
from src.application.services.doc_ingestion_service import DocIngestionService
from src.application.stages.s7_hybrid_rag_retriever import HybridRagRetrievalStage
from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent


@pytest.mark.asyncio
async def test_doc_ingestion_service_end_to_end() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        root = Path(tmp_dir)
        go_dir = root / "golang"
        go_dir.mkdir()
        (go_dir / "channels.md").write_text(
            "# Channels in Go\n\nChannels synchronize goroutines.\n\n```go\nch := make(chan int)\n```",
            encoding="utf-8",
        )

        # Nested hierarchy stack resolution: php/core -> PHP, php/laravel -> LARAVEL, javascript/core -> JAVASCRIPT, python -> PYTHON
        for sub, fname in [
            ("php/core", "types.md"),
            ("php/laravel", "eloquent.md"),
            ("javascript/core", "async.md"),
            ("javascript/react", "hooks.md"),
            ("javascript/inertia", "visits.md"),
            ("python", "fastapi.md"),
            ("databases/mongodb", "agg.md"),
            ("databases/postgresql", "jsonb.md"),
            ("databases/mysql", "innodb.md"),
            ("databases/sqlite", "fts5.md"),
        ]:
            d = root / sub
            d.mkdir(parents=True, exist_ok=True)
            (d / fname).write_text(f"# {sub}\n\nExample content for {sub}.", encoding="utf-8")

        chunker = MarkdownChunker()
        infinity = InfinityAdapter(in_memory=True)
        qdrant = QdrantAdapter(in_memory=True)
        service = DocIngestionService(chunker, infinity, qdrant)

        total = await service.ingest_directory(root)
        assert total >= 11
        stacks_seen = {chunk.stack for chunk, _ in qdrant._mem_store.values()}
        assert {
            TechStack.GOLANG,
            TechStack.PHP,
            TechStack.LARAVEL,
            TechStack.JAVASCRIPT,
            TechStack.REACT,
            TechStack.INERTIA,
            TechStack.PYTHON,
            TechStack.MONGODB,
            TechStack.POSTGRESQL,
            TechStack.MYSQL,
            TechStack.SQLITE,
        }.issubset(stacks_seen)

        # Check non-existent directory
        assert await service.ingest_directory(root / "nonexistent") == 0


@pytest.mark.asyncio
async def test_stage7_hybrid_rag_retriever_pipeline() -> None:
    qdrant = QdrantAdapter(in_memory=True)
    infinity = InfinityAdapter(in_memory=True)

    c1 = DocChunk("chk1", "Goroutine channel worker pool pattern in Go", "go.md", TechStack.GOLANG)
    c2 = DocChunk("chk2", "Laravel Eloquent relationships", "laravel.md", TechStack.LARAVEL)
    c3 = DocChunk("chk3", "Random unrelated note", "misc.md", TechStack.UNKNOWN)

    # Upsert with mock embeddings
    v1 = await infinity.embed_query(c1.content)
    v2 = await infinity.embed_query(c2.content)
    v3 = await infinity.embed_query(c3.content)
    await qdrant.upsert_chunks([c1, c2, c3], [v1, v2, v3])

    telemetry = AsyncMock(spec=ITelemetrySink)
    stage = HybridRagRetrievalStage(
        vector_store=qdrant,
        embedding_provider=infinity,
        reranker_provider=infinity,
        telemetry_sink=telemetry,
        candidate_limit=15,
        top_k=3,
        min_score=0.70,
    )

    ctx = PipelineContext.create_initial("test-session", "How to use worker pool in Go goroutines")
    ctx.transpiled_prompt = "worker pool pattern goroutines in Go"
    ctx.active_stacks = [TechStack.GOLANG]

    out_ctx = await stage.execute(ctx)
    assert len(out_ctx.rag_chunks) >= 1
    top_chunk = out_ctx.rag_chunks[0]
    assert top_chunk.chunk_id == "chk1"
    assert top_chunk.stack == TechStack.GOLANG
    assert top_chunk.rerank_score is not None
    assert top_chunk.rerank_score >= 0.70

    # Verify telemetry emission
    telemetry.emit.assert_awaited_once()
    event: TelemetryEvent = telemetry.emit.call_args[0][0]
    assert event.event_type == "RAG_RETRIEVAL_COMPLETED"
    assert isinstance(event.payload["candidates_count"], int)
    assert event.payload["candidates_count"] >= 1
    assert isinstance(event.payload["chunk_ids"], list)
    assert "chk1" in event.payload["chunk_ids"]


@pytest.mark.asyncio
async def test_stage7_empty_query_skips_retrieval() -> None:
    qdrant = QdrantAdapter(in_memory=True)
    infinity = InfinityAdapter(in_memory=True)
    stage = HybridRagRetrievalStage(qdrant, infinity, infinity)

    ctx = PipelineContext.create_initial("s1", "")
    ctx.transpiled_prompt = ""
    out_ctx = await stage.execute(ctx)
    assert out_ctx.rag_chunks == []


@pytest.mark.asyncio
async def test_stage7_unknown_stack_without_files_skips_retrieval() -> None:
    qdrant = QdrantAdapter(in_memory=True)
    infinity = InfinityAdapter(in_memory=True)
    stage = HybridRagRetrievalStage(qdrant, infinity, infinity)

    ctx = PipelineContext.create_initial("s2", "Hello! How can I assist you today?")
    ctx.active_stacks = [TechStack.UNKNOWN]
    out_ctx = await stage.execute(ctx)
    assert out_ctx.rag_chunks == []
