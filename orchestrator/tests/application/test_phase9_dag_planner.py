"""Integration and unit tests for Phase 9 DagTaskPlannerStage and Episodic Memory Folding."""

import pytest
from unittest.mock import AsyncMock

from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
from src.application.context.pipeline_context import PipelineContext
from src.application.stages.s4_dag_planner import FOLDED_MARKER, DagTaskPlannerStage
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.task_node import TaskStatus
from src.domain.value_objects.intent_type import IntentType
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent


@pytest.mark.asyncio
async def test_dag_planner_decomposes_complex_goal() -> None:
    store = RedisStateAdapter(in_memory=True)
    telemetry = AsyncMock(spec=ITelemetrySink)
    stage = DagTaskPlannerStage(store, telemetry_sink=telemetry)

    prompt = "Build auth system:\n1. Create user model\n2. Implement JWT token handler\n3. Write auth controller"
    ctx = PipelineContext.create_initial("sess_dag_1", prompt)
    ctx.set_intent(IntentType.COMPLEX_DAG)
    ctx.target_files = ["models/user.go", "auth/jwt.go", "controllers/auth.go"]

    out = await stage.execute(ctx)
    assert out.task_plan is not None
    plan = out.task_plan
    assert len(plan.steps) == 3
    assert plan.steps[0].task_id == "step_1"
    assert plan.steps[0].status == TaskStatus.IN_PROGRESS
    assert plan.steps[1].task_id == "step_2"
    assert plan.steps[1].status == TaskStatus.PENDING
    assert plan.steps[1].depends_on == ("step_1",)
    assert plan.steps[2].depends_on == ("step_2",)

    # Telemetry
    telemetry.emit.assert_awaited_once()
    ev: TelemetryEvent = telemetry.emit.call_args[0][0]
    assert ev.event_type == "TASK_PLAN_CREATED"


@pytest.mark.asyncio
async def test_episodic_memory_folding_and_step_progression() -> None:
    store = RedisStateAdapter(in_memory=True)
    telemetry = AsyncMock(spec=ITelemetrySink)
    stage = DagTaskPlannerStage(store, telemetry_sink=telemetry)

    # Turn 1: Decompose
    ctx1 = PipelineContext.create_initial("sess_fold", "Step 1: Inspect DB\nStep 2: Migrate schema")
    ctx1.set_intent(IntentType.COMPLEX_DAG)
    await stage.execute(ctx1)

    # Turn 2: Tool output arrives for Step 1
    tool_msg = ChatMessage(
        role=MessageRole.TOOL,
        content='<read_file_result path="schema.sql">\nCREATE TABLE users (id INT);\n</read_file_result>',
    )
    user_msg = ChatMessage(role=MessageRole.USER, content="Continue with schema migration")
    ctx2 = PipelineContext.create_initial("sess_fold", "Continue with schema migration", messages=[tool_msg, user_msg])
    ctx2.set_intent(IntentType.TOOL_FEEDBACK)
    ctx2.target_files = ["schema.sql"]

    out = await stage.execute(ctx2)
    plan = out.task_plan
    assert plan is not None

    # Step 1 should be COMPLETED with an EpisodicSummary
    step1 = plan.steps[0]
    assert step1.status == TaskStatus.COMPLETED
    assert step1.episodic_summary is not None
    assert "Completed" in step1.episodic_summary.summary_text

    # Step 2 should be transitioned to IN_PROGRESS
    step2 = plan.steps[1]
    assert step2.status == TaskStatus.IN_PROGRESS

    # Verify EPISODIC MEMORY FOLDING on context.messages
    assert len(out.messages) == 2
    assert out.messages[0].role == MessageRole.ASSISTANT
    assert FOLDED_MARKER in out.messages[0].content
    assert "step_1" in out.messages[0].content
    assert "<read_file_result" not in out.messages[0].content
    assert out.messages[1].content == "Continue with schema migration"

    # Verify persisted plan in store
    persisted = await store.load_task_plan("sess_fold")
    assert persisted is not None
    assert persisted.steps[0].status == TaskStatus.COMPLETED
    assert persisted.steps[1].status == TaskStatus.IN_PROGRESS


@pytest.mark.asyncio
async def test_dag_planner_default_decomposition() -> None:
    store = RedisStateAdapter(in_memory=True)
    stage = DagTaskPlannerStage(store)

    ctx = PipelineContext.create_initial("default_dag", "Refactor monolith into modules")
    ctx.set_intent(IntentType.COMPLEX_DAG)
    out = await stage.execute(ctx)

    assert out.task_plan is not None
    assert len(out.task_plan.steps) == 3
    assert out.task_plan.steps[0].title == "Inspect dependencies"
