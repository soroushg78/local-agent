"""Outbound port contract for dual observability sinks (Arize Phoenix OTel & Live HUD)."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Protocol, runtime_checkable


@dataclass(frozen=True, slots=True)
class TelemetryEvent:
    """Structured observability event emitted during pipeline execution."""

    event_type: str
    session_id: str
    stage_name: str
    payload: Mapping[str, object] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.event_type.strip():
            raise ValueError("TelemetryEvent.event_type must not be empty.")
        if not self.stage_name.strip():
            raise ValueError("TelemetryEvent.stage_name must not be empty.")


@runtime_checkable
class ITelemetrySink(Protocol):
    """Port interface for broadcasting pipeline metrics, traces, and HUD state updates."""

    async def emit(self, event: TelemetryEvent) -> None:
        """Dispatches a single structured telemetry event to the sink."""
        ...

    async def flush(self) -> None:
        """Flushes any buffered spans or events before shutdown."""
        ...


@runtime_checkable
class IHudBroadcaster(ITelemetrySink, Protocol):
    """Port interface for live WebSocket broadcasting and dashboard metrics snapshots."""

    def get_snapshot(self) -> dict[str, Any]:
        """Returns the current aggregated dashboard snapshot."""
        ...

    async def register(self, websocket: Any) -> None:
        """Registers an active client connection."""
        ...

    async def unregister(self, websocket: Any) -> None:
        """Unregisters a disconnected client connection."""
        ...
