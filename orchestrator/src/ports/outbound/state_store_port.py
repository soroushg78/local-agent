"""Outbound port contract for anti-amnesia task state and anti-loop counters (Redis)."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from src.domain.entities.task_node import TaskPlan
from src.domain.value_objects.action_fingerprint import ActionFingerprint


@runtime_checkable
class IStateStore(Protocol):
    """Port interface for session-scoped TaskPlan persistence and Circuit Breaker state."""

    async def increment_action_count(
        self,
        session_id: str,
        fingerprint: ActionFingerprint,
        ttl_seconds: int = 3600,
    ) -> int:
        """Atomically increments and returns the repetition count for an ActionFingerprint."""
        ...

    async def get_action_count(
        self,
        session_id: str,
        fingerprint: ActionFingerprint,
    ) -> int:
        """Returns the current repetition count for an ActionFingerprint (0 if unseen)."""
        ...

    async def save_task_plan(self, session_id: str, plan: TaskPlan) -> None:
        """Persists or updates the active TaskPlan for a session."""
        ...

    async def load_task_plan(self, session_id: str) -> TaskPlan | None:
        """Loads the active TaskPlan for a session, or None if no plan exists."""
        ...

    async def clear_session(self, session_id: str) -> None:
        """Deletes all state keys associated with session_id."""
        ...
