"""Tests for per-prompt execution trace logging and model thinking capture."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from pathlib import Path

from fastapi.testclient import TestClient

from src.adapters.telemetry.prompt_trace_logger import PromptTraceLogger, append_reasoning
from src.config.container import AppContainer
from src.config.settings import AppSettings
from src.domain.entities.chat_message import ChatMessage
from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.domain.value_objects.token_budget import TokenBudget
from src.main import create_app
from src.ports.outbound.llm_provider_port import LLMGenerationConfig
from src.ports.outbound.prompt_transpiler_port import TranspiledPrompt


class _FakeRagStage:
    stage_name = "Stage 7: HybridRagRetrieverStage"

    async def execute(self, ctx):  # type: ignore[no-untyped-def]
        ctx.intent = IntentType.CHAT_QUERY
        ctx.active_stacks = [TechStack.DEVOPS]
        ctx.rag_chunks = [
            DocChunk(
                chunk_id="c1",
                content="Use depends_on with condition: service_healthy in Compose.",
                source_path="docs_corpus/devops/docker/compose.md",
                stack=TechStack.DEVOPS,
                heading="Startup Order",
                dense_score=0.85,
                rerank_score=0.9123,
            )
        ]
        return ctx


class _NoOpTranspiler:
    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        return TranspiledPrompt(original_text=raw_prompt, english_spec=raw_prompt, was_translated=False)


class _ThinkingLLM:
    async def complete(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> str:
        append_reasoning("Checking Docker Compose healthcheck semantics...")
        return "<think>Verify condition: service_healthy</think>Use `depends_on`."

    async def stream_chat(
        self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None
    ) -> AsyncIterator[str]:
        append_reasoning("Streaming reasoning step 1...")
        yield "<think>Analyzing Nginx upstream</think>Use `proxy_pass`."

    async def count_tokens(self, text: str) -> int:
        return max(1, len(text.split()))

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        return sum(max(1, len(m.content.split())) for m in messages)


def test_per_prompt_trace_file_created_for_non_stream_and_stream(tmp_path: Path) -> None:
    """Every prompt creates one dedicated trace file recording stages, RAG chunks, and thinking."""
    llm = _ThinkingLLM()
    container = AppContainer(
        settings=AppSettings(prompt_logs_dir=str(tmp_path)),
        token_budget=TokenBudget.default_8k(),
        llm_provider=llm,
        tokenizer=llm,
        prompt_transpiler=_NoOpTranspiler(),
        prompt_trace_logger=PromptTraceLogger(log_dir=tmp_path),
        pipeline_stages=[_FakeRagStage()],
    )
    app = create_app(container=container)

    with TestClient(app) as client:
        r1 = client.post(
            "/v1/chat/completions",
            json={"messages": [{"role": "user", "content": "How does Docker depends_on work?"}], "stream": False},
        )
        assert r1.status_code == 200
        trace_name_1 = r1.headers.get("X-Symphonic-Trace-File")
        assert trace_name_1

        r2 = client.post(
            "/v1/chat/completions",
            json={"messages": [{"role": "user", "content": "Explain Nginx proxy_pass"}], "stream": True},
        )
        assert r2.status_code == 200
        trace_name_2 = r2.headers.get("X-Symphonic-Trace-File")
        assert trace_name_2 and trace_name_2 != trace_name_1

    log_files = sorted(tmp_path.glob("*.md"))
    assert len(log_files) == 2

    text_1 = (tmp_path / trace_name_1).read_text(encoding="utf-8")
    assert "Stage 7: HybridRagRetrieverStage" in text_1
    assert "docs_corpus/devops/docker/compose.md" in text_1
    assert "Checking Docker Compose healthcheck semantics..." in text_1
    assert "Verify condition: service_healthy" in text_1
    assert "Use `depends_on`." in text_1

    text_2 = (tmp_path / trace_name_2).read_text(encoding="utf-8")
    assert "Streaming reasoning step 1..." in text_2
    assert "Analyzing Nginx upstream" in text_2
    assert "Use `proxy_pass`." in text_2
