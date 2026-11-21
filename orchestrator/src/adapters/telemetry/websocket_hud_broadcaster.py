"""WebSocket Broadcaster Adapter for the Cockpit Live HUD."""

from __future__ import annotations

import asyncio
from collections.abc import Mapping
from datetime import datetime, timezone
import json
import logging
from typing import Any

from fastapi import WebSocket

from src.domain.value_objects.token_budget import TokenBudget
from src.ports.outbound.telemetry_port import IHudBroadcaster, TelemetryEvent

logger = logging.getLogger("symphonic.hud.broadcaster")


class WebsocketHudBroadcaster(IHudBroadcaster):
    """Broadcasts pipeline telemetry events and HUD snapshots to live dashboard clients."""

    def __init__(self, token_budget: TokenBudget | None = None) -> None:
        self._active_connections: set[WebSocket] = set()
        self._lock = asyncio.Lock()
        tb = token_budget or TokenBudget.default_8k()
        self._snapshot: dict[str, Any] = {
            "active_stage": "IDLE",
            "active_session": "none",
            "last_event_type": "INIT",
            "circuit_breaker": {"state": "CLOSED", "repeat_count": 0},
            "dependency_interceptor": {"active": True, "stubs_served": 0},
            "ast_syntax_guard": {"status": "ARMED", "repairs_count": 0},
            "token_budget": {
                "system": tb.block1_system_cap,
                "contracts": 0,
                "rag": 0,
                "history": 0,
                "prompt": 0,
                "reserve": tb.output_reserve,
                "total_used": tb.block1_system_cap,
                "max_context": tb.total_context,
            },
            "bilingual": {
                "raw_persian": "",
                "transpiled_spec": "",
                "transpiled": False,
                "latency_ms": 0.0,
            },
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    @property
    def connection_count(self) -> int:
        """Returns the number of currently connected WebSocket clients."""
        return len(self._active_connections)

    def get_snapshot(self) -> dict[str, Any]:
        """Returns the latest system metrics snapshot."""
        return dict(self._snapshot)

    async def register(self, websocket: Any) -> None:
        """Registers a new active WebSocket connection and sends the initial snapshot."""
        if hasattr(websocket, "accept"):
            await websocket.accept()
        async with self._lock:
            self._active_connections.add(websocket)
        logger.info("HUD WebSocket client connected. Active: %d", len(self._active_connections))
        try:
            init_payload = {"type": "snapshot", "data": self.get_snapshot()}
            if hasattr(websocket, "send_text"):
                await websocket.send_text(json.dumps(init_payload, ensure_ascii=False))
        except Exception as exc:
            logger.warning("Failed to send initial snapshot to HUD client: %s", exc)

    async def unregister(self, websocket: Any) -> None:
        """Safely removes a disconnected WebSocket client."""
        async with self._lock:
            self._active_connections.discard(websocket)
        logger.info("HUD WebSocket client disconnected. Active: %d", len(self._active_connections))

    async def emit(self, event: TelemetryEvent) -> None:
        """Atomically updates snapshot state and broadcasts to active clients."""
        async with self._lock:
            self._update_snapshot(event)
            targets = list(self._active_connections)

        message = {
            "type": "telemetry_event",
            "event_type": event.event_type,
            "session_id": event.session_id,
            "stage_name": event.stage_name,
            "payload": dict(event.payload),
            "timestamp": event.timestamp.isoformat(),
        }
        await self._broadcast_json(message, targets)

    async def flush(self) -> None:
        """No-op for WebSocket broadcasting as events are delivered in real-time."""
        pass

    async def _broadcast_json(self, data: Mapping[str, Any], targets: list[WebSocket]) -> None:
        """Broadcasts a JSON-serializable message to all target clients."""
        if not targets:
            return

        text = json.dumps(data, ensure_ascii=False)
        stale: list[WebSocket] = []
        for ws in targets:
            try:
                await ws.send_text(text)
            except Exception:
                stale.append(ws)

        if stale:
            async with self._lock:
                for ws in stale:
                    self._active_connections.discard(ws)

    def _update_snapshot(self, event: TelemetryEvent) -> None:
        """Mutates the internal snapshot based on incoming pipeline telemetry events."""
        self._snapshot["active_stage"] = event.stage_name
        self._snapshot["active_session"] = event.session_id
        self._snapshot["last_event_type"] = event.event_type
        self._snapshot["timestamp"] = event.timestamp.isoformat()

        p = event.payload
        if "token_budget" in p and isinstance(p["token_budget"], dict):
            self._snapshot["token_budget"].update(p["token_budget"])
        if "bilingual" in p and isinstance(p["bilingual"], dict):
            self._snapshot["bilingual"].update(p["bilingual"])
        if "circuit_breaker" in p and isinstance(p["circuit_breaker"], dict):
            self._snapshot["circuit_breaker"].update(p["circuit_breaker"])
        if "raw_persian" in p:
            self._snapshot["bilingual"]["raw_persian"] = str(p["raw_persian"])
        if "transpiled_spec" in p:
            self._snapshot["bilingual"]["transpiled_spec"] = str(p["transpiled_spec"])
            self._snapshot["bilingual"]["transpiled"] = True
