"""Edge cases and resilience tests for OpenAI router and container lifecycle."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import Any

import httpx
import pytest

from src.config.container import AppContainer
from src.config.settings import AppSettings
from src.domain.entities.chat_message import ChatMessage
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.domain.value_objects.token_budget import TokenBudget
from src.main import create_app
from src.ports.outbound.llm_provider_port import LLMGenerationConfig


class _FailingLLM:
    async def complete(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> str:
        raise httpx.ConnectError("Connection to llama-server refused")

    async def stream_chat(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> AsyncIterator[str]:
        raise httpx.ConnectError("Connection refused")
        yield ""  # pragma: no cover


class _FailingTranspiler:
    async def transpile(self, prompt: str) -> Any:
        raise TranspilationError("GPU slot busy", reason="timeout")


class _EchoLLM:
    async def complete(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> str:
        return "OK: " + messages[-1].content

    async def stream_chat(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> AsyncIterator[str]:
        yield "OK"


class _DummyTokenizer:
    async def count_tokens(self, text: str) -> int:
        return len(text.split())

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        return sum(len(m.content.split()) + 4 for m in messages)


@pytest.mark.asyncio
async def test_router_llm_failure_returns_503() -> None:
    """Verifies that an unreachable llama-server returns a clean HTTP 503 rather than crashing."""
    container = AppContainer(
        settings=AppSettings(served_model_name="symphonic-test-7b"),
        token_budget=TokenBudget.default_8k(),
        llm_provider=_FailingLLM(),
        tokenizer=_DummyTokenizer(),
        prompt_transpiler=_FailingTranspiler(),
    )
    app = create_app(container=container)
    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            resp = await client.post(
                "/v1/chat/completions",
                json={"messages": [{"role": "user", "content": "Hello"}]},
            )
            assert resp.status_code == 503
            assert "LLM inference engine error" in resp.json()["detail"]


@pytest.mark.asyncio
async def test_router_session_id_passthrough() -> None:
    """Verifies that custom Roo Code X-Session-Id header is propagated to response."""
    container = AppContainer(
        settings=AppSettings(),
        token_budget=TokenBudget.default_8k(),
        llm_provider=_EchoLLM(),
        tokenizer=_DummyTokenizer(),
        prompt_transpiler=_FailingTranspiler(),
    )
    app = create_app(container=container)
    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            resp = await client.post(
                "/v1/chat/completions",
                headers={"X-Session-Id": "roo-task-999"},
                json={"messages": [{"role": "user", "content": "Hello"}]},
            )
            assert resp.status_code == 200
            assert resp.headers["X-Symphonic-Session-Id"] == "roo-task-999"


@pytest.mark.asyncio
async def test_router_transpiler_error_graceful_fallback() -> None:
    """Verifies that a transpilation error falls back to the raw prompt without crashing."""
    container = AppContainer(
        settings=AppSettings(),
        token_budget=TokenBudget.default_8k(),
        llm_provider=_EchoLLM(),
        tokenizer=_DummyTokenizer(),
        prompt_transpiler=_FailingTranspiler(),
    )
    app = create_app(container=container)
    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            resp = await client.post(
                "/v1/chat/completions",
                json={"messages": [{"role": "user", "content": "تست فارسی"}]},
            )
            assert resp.status_code == 200
            assert resp.headers["X-Symphonic-Transpiled"] == "false"
            assert "تست فارسی" in resp.json()["choices"][0]["message"]["content"]


@pytest.mark.asyncio
async def test_app_container_shutdown_lifecycle() -> None:
    """Verifies that container shutdown flushes sinks and closes connections cleanly."""
    container = AppContainer.build()
    await container.shutdown()
