"""Unit tests for Phase 8 Vector and Embedding adapters (MarkdownChunker, Qdrant, Infinity)."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from src.adapters.embedding.infinity_adapter import InfinityAdapter, _pseudo_embed
from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.adapters.vector.qdrant_adapter import QdrantAdapter, _cosine
from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack


def test_markdown_chunker_preserves_code_fences() -> None:
    chunker = MarkdownChunker(max_chunk_chars=100)
    doc = (
        "# Title\n\nIntro line.\n\n"
        "```go\nfunc Worker() {\n    // long code block that exceeds chunk size\n    doWork()\n}\n```\n\n"
        "After code."
    )
    chunks = chunker.chunk_document(doc, "test.md", TechStack.GOLANG)
    assert len(chunks) >= 2
    # Ensure code block is not split across multiple chunks
    code_chunk = [c for c in chunks if "func Worker()" in c.content][0]
    assert "```go" in code_chunk.content
    assert "```" in code_chunk.content
    assert code_chunk.heading == "Title"
    assert code_chunk.stack == TechStack.GOLANG


def test_markdown_chunker_empty_and_headings() -> None:
    chunker = MarkdownChunker()
    assert chunker.chunk_document("", "empty.md", TechStack.LARAVEL) == []
    doc = "# Head 1\nContent 1\n## Head 2\nContent 2"
    chunks = chunker.chunk_document(doc, "head.md", TechStack.LARAVEL)
    assert len(chunks) >= 1
    assert any(c.heading in ("Head 1", "Head 2") for c in chunks)


@pytest.mark.asyncio
async def test_qdrant_adapter_in_memory_crud_and_filter() -> None:
    qdrant = QdrantAdapter(in_memory=True)
    c1 = DocChunk("c1", "Go worker pool", "go.md", TechStack.GOLANG)
    c2 = DocChunk("c2", "Laravel Eloquent", "laravel.md", TechStack.LARAVEL)

    emb1 = [1.0] + [0.0] * 383
    emb2 = [0.0, 1.0] + [0.0] * 382
    inserted = await qdrant.upsert_chunks([c1, c2], [emb1, emb2])
    assert inserted == 2

    # Search with stack filter
    results = await qdrant.hybrid_search(
        query_text="worker",
        query_vector=emb1,
        stacks=[TechStack.GOLANG],
        limit=5,
    )
    assert len(results) == 1
    assert results[0].chunk_id == "c1"

    # Delete
    deleted = await qdrant.delete_by_source("go.md")
    assert deleted == 1
    assert len(qdrant._mem_store) == 1


@pytest.mark.asyncio
async def test_infinity_adapter_fallback_and_reranking() -> None:
    infinity = InfinityAdapter(in_memory=True)
    vec = await infinity.embed_query("Go goroutines")
    assert len(vec) == 384
    norm = sum(x * x for x in vec) ** 0.5
    assert abs(norm - 1.0) < 1e-4

    c1 = DocChunk("c1", "Worker Pool in Go goroutines", "go.md", TechStack.GOLANG, dense_score=0.8)
    c2 = DocChunk("c2", "Something completely unrelated", "other.md", TechStack.LARAVEL, dense_score=0.2)

    reranked = await infinity.rerank("Worker Pool Go", [c1, c2], top_k=2)
    assert len(reranked) == 2
    assert reranked[0].chunk_id == "c1"
    assert reranked[0].rerank_score is not None
    assert reranked[1].rerank_score is not None
    assert reranked[0].rerank_score > reranked[1].rerank_score
    assert reranked[0].passes_threshold(0.70)


@pytest.mark.asyncio
async def test_infinity_adapter_http_success() -> None:
    adapter = InfinityAdapter(base_url="http://fake-infinity:7997")
    mock_resp_embed = MagicMock(status_code=200)
    mock_resp_embed.json.return_value = {"data": [{"embedding": [0.1] * 384}]}

    mock_resp_rerank = MagicMock(status_code=200)
    mock_resp_rerank.json.return_value = {
        "results": [{"index": 0, "relevance_score": 0.88}]
    }

    with patch("httpx.AsyncClient.post") as mock_post:
        mock_post.side_effect = [mock_resp_embed, mock_resp_rerank]
        emb = await adapter.embed_texts(["hello"])
        assert len(emb[0]) == 384

        chunk = DocChunk("chk1", "hello world", "test.md", TechStack.REACT)
        reranked = await adapter.rerank("hello", [chunk], top_k=1)
        assert len(reranked) == 1
        assert reranked[0].rerank_score == 0.88
