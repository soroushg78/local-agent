"""Integration tests for Phase 12 E2E 9-stage pipeline turn and Circuit Breaker."""

from __future__ import annotations

import httpx
import pytest

from src.main import create_app
from tests.presentation.phase12_helpers import DummyE2ELLM, create_test_container


@pytest.mark.asyncio
async def test_e2e_full_pipeline_turn_non_stream_and_stream() -> None:
    """Tests end-to-end multi-stage pipeline execution with non-streaming and SSE streaming."""
    dummy = DummyE2ELLM()
    container = create_test_container(dummy)
    app = create_app(container=container)

    payload = {
        "model": "symphonic-qwen2.5-coder-7b",
        "messages": [{"role": "user", "content": "Please implement main.go in Go."}],
        "stream": False,
    }

    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            resp = await client.post("/v1/chat/completions", json=payload, headers={"x-session-id": "e2e-turn-1"})
            assert resp.status_code == 200
            data = resp.json()
            assert "choices" in data
            assert len(data["choices"]) > 0
            assert resp.headers.get("X-Symphonic-Session-Id") == "e2e-turn-1"

            payload["stream"] = True
            stream_resp = await client.post("/v1/chat/completions", json=payload, headers={"x-session-id": "e2e-turn-2"})
            assert stream_resp.status_code == 200
            assert "text/event-stream" in stream_resp.headers.get("content-type", "")
            lines = [line.strip() for line in stream_resp.text.split("\n") if line.strip().startswith("data:")]
            assert len(lines) >= 2
            assert lines[-1] == "data: [DONE]"


@pytest.mark.asyncio
async def test_e2e_circuit_breaker_loop_interception() -> None:
    """Tests that repeating actions 3 times trips the circuit breaker and yields intervention."""
    dummy = DummyE2ELLM()
    container = create_test_container(dummy)
    app = create_app(container=container)

    tool_body = '<write_to_file path="pkg/calc.go">package pkg\nfunc Add() int { return 1 }</write_to_file>'
    msg_history = [
        {"role": "user", "content": "Implement calculator in pkg/calc.go"},
        {"role": "assistant", "content": f"Writing file\n{tool_body}"},
    ]

    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            # Turn 1: count = 1
            r1 = await client.post("/v1/chat/completions", json={"messages": msg_history}, headers={"x-session-id": "loop-sess"})
            assert r1.status_code == 200

            # Turn 2: count = 2 (warning injected)
            r2 = await client.post("/v1/chat/completions", json={"messages": msg_history}, headers={"x-session-id": "loop-sess"})
            assert r2.status_code == 200

            # Turn 3: count = 3 -> CircuitOpenError triggered in non-stream
            r3 = await client.post("/v1/chat/completions", json={"messages": msg_history}, headers={"x-session-id": "loop-sess"})
            assert r3.status_code == 200
            assert r3.headers.get("X-Symphonic-Circuit-Breaker") == "tripped"
            assert "<ask_followup_question>" in r3.json()["choices"][0]["message"]["content"]

            # Same in streaming mode for another session
            await client.post("/v1/chat/completions", json={"messages": msg_history}, headers={"x-session-id": "loop-stream-sess"})
            await client.post("/v1/chat/completions", json={"messages": msg_history}, headers={"x-session-id": "loop-stream-sess"})
            r_stream = await client.post(
                "/v1/chat/completions",
                json={"messages": msg_history, "stream": True},
                headers={"x-session-id": "loop-stream-sess"},
            )
            assert r_stream.status_code == 200
            assert r_stream.headers.get("X-Symphonic-Circuit-Breaker") == "tripped"
            assert "<ask_followup_question>" in r_stream.text
            assert "data: [DONE]" in r_stream.text
