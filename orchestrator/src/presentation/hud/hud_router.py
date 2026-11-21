"""Presentation router for the Cockpit Live HUD (Web Dashboard & WebSocket)."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

from src.adapters.telemetry.websocket_hud_broadcaster import WebsocketHudBroadcaster
from src.ports.outbound.telemetry_port import TelemetryEvent

logger = logging.getLogger("symphonic.hud.router")

hud_router = APIRouter(tags=["Cockpit Live HUD"])

TEMPLATE_PATH = Path(__file__).parent / "templates" / "index.html"


class TestEventDTO(BaseModel):
    """Payload schema for testing HUD telemetry broadcasts via REST."""

    event_type: str = Field(default="USER_PROMPT_TRANSPILING")
    session_id: str = Field(default="test-session-001")
    stage_name: str = Field(default="Stage 2: BilingualPromptTranspiler")
    payload: dict[str, Any] = Field(default_factory=dict)


def get_broadcaster() -> WebsocketHudBroadcaster:
    """Dependency provider for WebsocketHudBroadcaster from container."""
    from src.config.container import get_container

    return get_container().hud_broadcaster


@hud_router.get("/hud", response_class=HTMLResponse)
async def serve_hud_dashboard() -> HTMLResponse:
    """Serves the Cockpit Live HUD single-page dashboard."""
    if not TEMPLATE_PATH.is_file():
        return HTMLResponse(
            content="<h1>HUD template not found</h1>",
            status_code=500,
        )
    html_content = TEMPLATE_PATH.read_text(encoding="utf-8")
    return HTMLResponse(content=html_content, status_code=200)


@hud_router.websocket("/hud/ws")
async def hud_websocket_endpoint(
    websocket: WebSocket,
    broadcaster: WebsocketHudBroadcaster = Depends(get_broadcaster),
) -> None:
    """Live WebSocket feed streaming telemetry events and metric snapshots to the HUD."""
    await broadcaster.register(websocket)
    try:
        while True:
            # Keep connection alive; process any client pings
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_text("pong")
    except WebSocketDisconnect:
        await broadcaster.unregister(websocket)
    except Exception as exc:
        logger.warning("HUD WebSocket connection terminated unexpectedly: %s", exc)
        await broadcaster.unregister(websocket)


@hud_router.get("/hud/api/snapshot")
async def get_hud_snapshot(
    broadcaster: WebsocketHudBroadcaster = Depends(get_broadcaster),
) -> JSONResponse:
    """Returns the current aggregated metrics snapshot."""
    return JSONResponse(content=broadcaster.get_snapshot())


@hud_router.post("/hud/api/test-event")
async def emit_test_event(
    dto: TestEventDTO,
    broadcaster: WebsocketHudBroadcaster = Depends(get_broadcaster),
) -> dict[str, str]:
    """Test hook to emit a mock telemetry event directly into the HUD WebSocket stream."""
    event = TelemetryEvent(
        event_type=dto.event_type,
        session_id=dto.session_id,
        stage_name=dto.stage_name,
        payload=dto.payload,
    )
    await broadcaster.emit(event)
    return {"status": "emitted", "event_type": dto.event_type}
