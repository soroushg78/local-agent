"""Unit tests for Phase 9 RedisStateAdapter (TaskPlan persistence and action counters)."""

import pytest
from unittest.mock import AsyncMock, MagicMock

from src.adapters.graph_and_state.redis_state_adapter import (
    RedisStateAdapter,
    _deserialize_plan,
    _serialize_plan,
)
from src.domain.entities.task_node import EpisodicSummary, SubTask, TaskPlan, TaskStatus
from src.domain.value_objects.action_fingerprint import ActionFingerprint


def test_serialize_and_deserialize_task_plan() -> None:
    plan = TaskPlan(plan_id="plan_1", goal="Build authentication")
    s1 = SubTask("step_1", "Model", "Create User model", ("models/user.go",), (), TaskStatus.COMPLETED)
    s1.episodic_summary = EpisodicSummary("step_1", "User model created", ("models/user.go",))
    s2 = SubTask("step_2", "Service", "Add auth service", ("service/auth.go",), ("step_1",), TaskStatus.IN_PROGRESS)
    plan.add_step(s1)
    plan.add_step(s2)

    raw_json = _serialize_plan(plan)
    assert "plan_1" in raw_json
    assert "User model created" in raw_json

    restored = _deserialize_plan(raw_json)
    assert restored.plan_id == "plan_1"
    assert len(restored.steps) == 2
    assert restored.steps[0].status == TaskStatus.COMPLETED
    assert restored.steps[0].episodic_summary is not None
    assert restored.steps[0].episodic_summary.summary_text == "User model created"
    assert restored.steps[1].status == TaskStatus.IN_PROGRESS


@pytest.mark.asyncio
async def test_redis_state_adapter_in_memory_flow() -> None:
    adapter = RedisStateAdapter(in_memory=True)
    fp = ActionFingerprint.from_action(tool_name="write_file", target_file="main.go", raw_content="package main")

    # Counter checks
    c1 = await adapter.increment_action_count("sess_1", fp)
    assert c1 == 1
    c2 = await adapter.increment_action_count("sess_1", fp)
    assert c2 == 2
    assert await adapter.get_action_count("sess_1", fp) == 2

    # Plan persistence
    plan = TaskPlan("p_123", "Refactor system")
    plan.add_step(SubTask("s_1", "Read", "Read files", (), (), TaskStatus.IN_PROGRESS))
    await adapter.save_task_plan("sess_1", plan)

    loaded = await adapter.load_task_plan("sess_1")
    assert loaded is not None
    assert loaded.plan_id == "p_123"

    # Clear session
    await adapter.clear_session("sess_1")
    assert await adapter.load_task_plan("sess_1") is None
    assert await adapter.get_action_count("sess_1", fp) == 0


@pytest.mark.asyncio
async def test_redis_state_adapter_live_client_mock() -> None:
    adapter = RedisStateAdapter(redis_url="redis://localhost:6379/0", in_memory=False)
    mock_client = AsyncMock()
    mock_client.incr.return_value = 1
    mock_client.get.return_value = '{"plan_id": "p1", "goal": "g", "steps": []}'
    mock_client.keys.return_value = ["task_plan:s1", "action_count:s1:123"]
    adapter._client = mock_client

    fp = ActionFingerprint.from_action(tool_name="read", target_file="x.go", raw_content="code")
    count = await adapter.increment_action_count("s1", fp)
    assert count == 1
    mock_client.expire.assert_awaited_once()

    plan = await adapter.load_task_plan("s1")
    assert plan is not None
    assert plan.plan_id == "p1"

    await adapter.clear_session("s1")
    mock_client.delete.assert_awaited_once()
