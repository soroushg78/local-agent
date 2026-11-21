"""Redis state store adapter implementing IStateStore for TaskPlan and anti-loop counters."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from typing import Any

from src.domain.entities.task_node import EpisodicSummary, SubTask, TaskPlan, TaskStatus
from src.domain.value_objects.action_fingerprint import ActionFingerprint
from src.ports.outbound.state_store_port import IStateStore

logger = logging.getLogger(__name__)


def _serialize_plan(plan: TaskPlan) -> str:
    """Serializes a TaskPlan entity into a JSON string."""
    return json.dumps({
        "plan_id": plan.plan_id,
        "goal": plan.goal,
        "steps": [
            {
                "task_id": s.task_id,
                "title": s.title,
                "description": s.description,
                "target_files": list(s.target_files),
                "depends_on": list(s.depends_on),
                "status": s.status.value,
                "episodic_summary": {
                    "task_id": s.episodic_summary.task_id,
                    "summary_text": s.episodic_summary.summary_text,
                    "touched_files": list(s.episodic_summary.touched_files),
                    "created_at": s.episodic_summary.created_at.isoformat(),
                }
                if s.episodic_summary
                else None,
            }
            for s in plan.steps
        ],
    })


def _deserialize_plan(raw: str) -> TaskPlan:
    """Deserializes a JSON string into a TaskPlan entity."""
    d = json.loads(raw)
    plan = TaskPlan(plan_id=d["plan_id"], goal=d["goal"])
    for s_dict in d.get("steps", []):
        ep = None
        if s_dict.get("episodic_summary"):
            ep_dict = s_dict["episodic_summary"]
            dt = datetime.fromisoformat(ep_dict["created_at"])
            ep = EpisodicSummary(
                task_id=ep_dict["task_id"],
                summary_text=ep_dict["summary_text"],
                touched_files=tuple(ep_dict.get("touched_files", [])),
                created_at=dt,
            )
        step = SubTask(
            task_id=s_dict["task_id"],
            title=s_dict["title"],
            description=s_dict["description"],
            target_files=tuple(s_dict.get("target_files", [])),
            depends_on=tuple(s_dict.get("depends_on", [])),
            status=TaskStatus(s_dict["status"]),
            episodic_summary=ep,
        )
        plan.add_step(step)
    return plan


class RedisStateAdapter(IStateStore):
    """Adapter persisting task state & action frequencies in Redis with in-memory fallback."""

    def __init__(
        self,
        redis_url: str = "redis://localhost:6379/0",
        in_memory: bool = False,
    ) -> None:
        self._redis_url = redis_url
        self._in_memory = in_memory
        self._client: Any = None
        self._plans: dict[str, TaskPlan] = {}
        self._counts: dict[str, int] = {}

    async def _get_client(self) -> Any:
        if self._in_memory:
            return None
        if self._client is None:
            try:
                import redis.asyncio as aioredis

                client = aioredis.from_url(self._redis_url, decode_responses=True)
                await client.ping()
                self._client = client
            except Exception as exc:
                logger.warning("Redis unavailable (%s); using in-memory state store.", exc)
                self._in_memory = True
                self._client = None
        return self._client

    async def increment_action_count(
        self,
        session_id: str,
        fingerprint: ActionFingerprint,
        ttl_seconds: int = 3600,
    ) -> int:
        """Atomically increments repetition count for an action fingerprint."""
        key = f"action_count:{session_id}:{fingerprint.digest}"
        client = await self._get_client()
        if client is not None:
            count = await client.incr(key)
            if count == 1:
                await client.expire(key, ttl_seconds)
            return int(count)

        self._counts[key] = self._counts.get(key, 0) + 1
        return self._counts[key]

    async def get_action_count(
        self,
        session_id: str,
        fingerprint: ActionFingerprint,
    ) -> int:
        """Returns the current repetition count for an action fingerprint."""
        key = f"action_count:{session_id}:{fingerprint.digest}"
        client = await self._get_client()
        if client is not None:
            val = await client.get(key)
            return int(val) if val else 0
        return self._counts.get(key, 0)

    async def save_task_plan(self, session_id: str, plan: TaskPlan) -> None:
        """Persists the session TaskPlan."""
        client = await self._get_client()
        if client is not None:
            key = f"task_plan:{session_id}"
            await client.set(key, _serialize_plan(plan))
            return
        self._plans[session_id] = plan

    async def load_task_plan(self, session_id: str) -> TaskPlan | None:
        """Loads the session TaskPlan, or returns None if no plan is stored."""
        client = await self._get_client()
        if client is not None:
            key = f"task_plan:{session_id}"
            val = await client.get(key)
            return _deserialize_plan(val) if val else None
        return self._plans.get(session_id)

    async def clear_session(self, session_id: str) -> None:
        """Deletes all session keys."""
        client = await self._get_client()
        if client is not None:
            keys = await client.keys(f"*:{session_id}*")
            if keys:
                await client.delete(*keys)
            return
        self._plans.pop(session_id, None)
        to_del = [k for k in self._counts if f":{session_id}:" in k]
        for k in to_del:
            del self._counts[k]
