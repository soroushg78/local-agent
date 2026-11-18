"""Unit tests for Phase 3: LlamaCppAdapter, PromptTranspiler, and OpenAI v1 Router."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
import json
from pathlib import Path

import httpx
import pytest

from src.adapters.llm.llama_cpp_adapter import LlamaCppAdapter
from src.adapters.llm.llm_prompt_transpiler import LlmPromptTranspilerAdapter
from src.config.container import AppContainer
from src.config.settings import AppSettings
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.domain.value_objects.token_budget import TokenBudget
from src.main import create_app
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler
from src.ports.outbound.tokenizer_port import ITokenizer

SRC_ROOT = Path(__file__).resolve().parents[2] / "src"


def _make_mock_llama_client() -> httpx.AsyncClient:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/tokenize":
            body = json.loads(request.content.decode("utf-8"))
            tokens = list(range(len(str(body.get("content", "")).split())))
            return httpx.Response(200, json={"tokens": tokens})

        if request.url.path == "/v1/chat/completions":
            body = json.loads(request.content.decode("utf-8"))
            if body.get("stream"):
                sse = (
                    'data: {"choices":[{"delta":{"content":"Hello "}}]}\n\n'
                    'data: {"choices":[{"delta":{"content":"Go!"}}]}\n\n'
                    "data: [DONE]\n\n"
                )
                return httpx.Response(200, content=sse.encode("utf-8"))
            return httpx.Response(
                200,
                json={"choices": [{"message": {"content": "Write a Go function Add(a, b int) int"}}]},
            )
        return httpx.Response(404)

    return httpx.AsyncClient(
        base_url="http://mock-llama:8080",
        transport=httpx.MockTransport(handler),
    )


class TestLlamaCppAdapter:
    async def test_conforms_to_protocols_and_counts_tokens(self) -> None:
        client = _make_mock_llama_client()
        adapter = LlamaCppAdapter(
            base_url="http://mock-llama:8080",
            model_name="qwen-test",
            client=client,
        )
        assert isinstance(adapter, ILLMProvider)
        assert isinstance(adapter, ITokenizer)

        assert await adapter.count_tokens("") == 0
        assert await adapter.count_tokens("one two three") == 3
        msgs = [ChatMessage(role=MessageRole.USER, content="hello world")]
        assert await adapter.count_messages_tokens(msgs) == 4 + 2 + 2
        await client.aclose()

    async def test_complete_and_stream_chat(self) -> None:
        client = _make_mock_llama_client()
        adapter = LlamaCppAdapter(
            base_url="http://mock-llama:8080",
            model_name="qwen-test",
            client=client,
        )
        msgs = [ChatMessage(role=MessageRole.USER, content="Hi")]
        reply = await adapter.complete(msgs)
        assert "Add(a, b int)" in reply

        chunks = [c async for c in adapter.stream_chat(msgs)]
        assert "".join(chunks) == "Hello Go!"
        await client.aclose()


class _FakeLLM:
    def __init__(self, reply: str = "Translated spec") -> None:
        self.reply = reply
        self.calls: list[tuple[list[ChatMessage], LLMGenerationConfig | None]] = []

    async def complete(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> str:
        self.calls.append((list(messages), config))
        return self.reply

    async def stream_chat(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> AsyncIterator[str]:
        self.calls.append((list(messages), config))
        for token in ("سلام ", "دنیا"):
            yield token


class _FakeTokenizer:
    async def count_tokens(self, text: str) -> int:
        return len(text.split())

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        return sum(len(m.content.split()) + 4 for m in messages)


class TestPromptTranspilerAndOpenAIRouter:
    async def test_transpiler_skips_english_and_translates_persian(self) -> None:
        fake_llm = _FakeLLM(reply="Implement cancelOrder in OrderService.php")
        transpiler = LlmPromptTranspilerAdapter(fake_llm)
        assert isinstance(transpiler, IPromptTranspiler)

        en = await transpiler.transpile("Add cancelOrder to OrderService.php")
        assert en.was_translated is False
        assert len(fake_llm.calls) == 0

        fa = await transpiler.transpile("متد cancelOrder رو به OrderService.php اضافه کن")
        assert fa.was_translated is True
        assert fa.detected_language == "fa"
        assert "OrderService.php" in fa.english_spec
        assert fake_llm.calls[0][1] is not None
        assert fake_llm.calls[0][1].temperature == 0.0

        with pytest.raises(TranspilationError):
            await transpiler.transpile("   ")

    async def test_openai_router_models_non_stream_and_sse_stream(self) -> None:
        fake_llm = _FakeLLM(reply="Add health check route in Go")
        container = AppContainer(
            settings=AppSettings(served_model_name="symphonic-test-7b"),
            token_budget=TokenBudget.default_8k(),
            llm_provider=fake_llm,
            tokenizer=_FakeTokenizer(),
            prompt_transpiler=LlmPromptTranspilerAdapter(fake_llm),
        )
        app = create_app(container=container)

        async with app.router.lifespan_context(app):
            transport = httpx.ASGITransport(app=app)
            async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
                models_resp = await client.get("/v1/models")
                assert models_resp.status_code == 200
                assert models_resp.json()["data"][0]["id"] == "symphonic-test-7b"

                # Non-streaming Persian request
                resp = await client.post(
                    "/v1/chat/completions",
                    json={
                        "model": "symphonic-test-7b",
                        "messages": [{"role": "user", "content": "یه روت سلامت در Go بنویس"}],
                        "stream": False,
                    },
                )
                assert resp.status_code == 200
                assert resp.headers["X-Symphonic-Transpiled"] == "true"
                assert "Go" in resp.headers["X-Symphonic-Transpiled-Spec"]
                assert int(resp.headers["X-Symphonic-Prompt-Tokens"]) > 0
                assert resp.json()["choices"][0]["message"]["content"]

                # Streaming SSE Persian request
                stream_resp = await client.post(
                    "/v1/chat/completions",
                    json={
                        "model": "symphonic-test-7b",
                        "messages": [{"role": "user", "content": "یه روت سلامت در Go بنویس"}],
                        "stream": True,
                    },
                )
                assert stream_resp.status_code == 200
                assert "text/event-stream" in stream_resp.headers["content-type"]
                assert "data: [DONE]" in stream_resp.text
                assert "سلام" in stream_resp.text


def test_phase3_files_respect_srp_line_limit() -> None:
    phase3_files = [
        SRC_ROOT / "config/settings.py",
        SRC_ROOT / "config/container.py",
        SRC_ROOT / "adapters/llm/llama_cpp_adapter.py",
        SRC_ROOT / "adapters/llm/llm_prompt_transpiler.py",
        SRC_ROOT / "presentation/schemas/openai_DTOs.py",
        SRC_ROOT / "presentation/api/v1_openai_router.py",
        SRC_ROOT / "main.py",
    ]
    for py_file in phase3_files:
        line_count = len(py_file.read_text(encoding="utf-8").splitlines())
        assert line_count <= 200, f"{py_file.name} has {line_count} lines (limit: 200)"
