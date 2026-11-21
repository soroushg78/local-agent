"""Unit tests for Phase 4: Cockpit Live HUD, WebSocket Broadcaster, and Phoenix OTel."""

from __future__ import annotations

import json
from unittest.mock import AsyncMock, MagicMock

from fastapi.testclient import TestClient
import pytest

from src.adapters.telemetry.phoenix_otel_adapter import PhoenixOtelAdapter
from src.adapters.telemetry.websocket_hud_broadcaster import WebsocketHudBroadcaster
from src.config.container import AppContainer
from src.main import create_app
from src.ports.outbound.telemetry_port import TelemetryEvent


@pytest.mark.asyncio
async def test_websocket_hud_broadcaster_emit_and_snapshot() -> None:
    """Verifies that WebsocketHudBroadcaster updates state and broadcasts to active websockets."""
    broadcaster = WebsocketHudBroadcaster()
    mock_ws = AsyncMock()

    await broadcaster.register(mock_ws)
    assert broadcaster.connection_count == 1
    mock_ws.accept.assert_awaited_once()
    mock_ws.send_text.assert_awaited_once()  # Initial snapshot

    # Emit a TelemetryEvent with token budget and bilingual data
    event = TelemetryEvent(
        event_type="PROMPT_PROCESSED",
        session_id="test-sess-1",
        stage_name="Stage 2: Transpiler",
        payload={
            "raw_persian": "سلام دنیا",
            "transpiled_spec": "print hello world",
            "token_budget": {"prompt": 45, "contracts": 120},
        },
    )
    await broadcaster.emit(event)

    snapshot = broadcaster.get_snapshot()
    assert snapshot["active_stage"] == "Stage 2: Transpiler"
    assert snapshot["bilingual"]["raw_persian"] == "سلام دنیا"
    assert snapshot["bilingual"]["transpiled_spec"] == "print hello world"
    assert snapshot["token_budget"]["prompt"] == 45
    assert snapshot["token_budget"]["contracts"] == 120

    # Unregister
    await broadcaster.unregister(mock_ws)
    assert broadcaster.connection_count == 0


@pytest.mark.asyncio
async def test_phoenix_otel_adapter_lifecycle() -> None:
    """Verifies that PhoenixOtelAdapter handles events and flush safely without crashing."""
    adapter = PhoenixOtelAdapter(endpoint="http://localhost:4317", enabled=False)
    event = TelemetryEvent(
        event_type="SPAN_TEST",
        session_id="sess-xyz",
        stage_name="Stage 7: RAG",
        payload={"docs_count": 3, "latency": 0.12},
    )
    # Should execute cleanly in enabled or mock mode
    await adapter.emit(event)
    await adapter.flush()


def test_hud_html_endpoint() -> None:
    """Tests GET /hud serves HTTP 200 with HTML content."""
    container = AppContainer.build()
    app = create_app(container)
    client = TestClient(app)

    resp = client.get("/hud")
    assert resp.status_code == 200
    assert "text/html" in resp.headers["content-type"]
    assert "Symphonic Cockpit Live HUD" in resp.text
    assert "Alpine.js" in resp.text or "alpinejs" in resp.text


def test_hud_api_snapshot_and_test_event() -> None:
    """Tests /hud/api/snapshot and /hud/api/test-event REST endpoints."""
    container = AppContainer.build()
    app = create_app(container)
    client = TestClient(app)

    # 1. Check snapshot
    snap_resp = client.get("/hud/api/snapshot")
    assert snap_resp.status_code == 200
    snap = snap_resp.json()
    assert "token_budget" in snap
    assert "circuit_breaker" in snap

    # 2. Emit test event via REST
    payload = {
        "event_type": "TEST_TRIGGERED",
        "session_id": "rest-sess",
        "stage_name": "Stage 4: DAG",
        "payload": {"raw_persian": "تست REST", "transpiled_spec": "REST test"},
    }
    event_resp = client.post("/hud/api/test-event", json=payload)
    assert event_resp.status_code == 200
    assert event_resp.json()["status"] == "emitted"

    # Verify snapshot was mutated
    updated = client.get("/hud/api/snapshot").json()
    assert updated["active_stage"] == "Stage 4: DAG"


def test_hud_websocket_connection() -> None:
    """Tests WebSocket /hud/ws connection, snapshot transmission, and ping-pong."""
    container = AppContainer.build()
    app = create_app(container)
    client = TestClient(app)

    with client.websocket_connect("/hud/ws") as websocket:
        init_data = websocket.receive_text()
        parsed = json.loads(init_data)
        assert parsed["type"] == "snapshot"
        assert "token_budget" in parsed["data"]

        # Ping
        websocket.send_text("ping")
        pong = websocket.receive_text()
        assert pong == "pong"
