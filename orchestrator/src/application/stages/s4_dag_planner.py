"""Stage 4: Anti-Amnesia Task DAG Planner and Episodic Memory Folding Stage."""

from __future__ import annotations

import logging
import re
from typing import Any

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.task_node import EpisodicSummary, SubTask, TaskPlan, TaskStatus
from src.domain.value_objects.intent_type import IntentType
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.state_store_port import IStateStore
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)

_STEP_PATTERN = re.compile(r"^(?:(?:Step|\d+)[.:\s]\s*)(.+)$", re.IGNORECASE | re.MULTILINE)
FOLDED_MARKER = "[Episodic Memory Fold:"


class DagTaskPlannerStage(IPipelineStage):
    """Stage 4: Breaks complex goals into DAG SubTasks and folds completed episode history."""

    def __init__(
        self,
        state_store: IStateStore,
        telemetry_sink: ITelemetrySink | None = None,
    ) -> None:
        self._state_store = state_store
        self._telemetry_sink = telemetry_sink

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage."""
        return "Stage 4: DagTaskPlanner"

    async def execute(self, context: ContextT) -> ContextT:
        """Manages TaskPlan lifecycle, progresses active steps, and folds completed history."""
        plan = context.task_plan or await self._state_store.load_task_plan(context.session_id)

        if plan is not None and plan.active_step() is not None:
            active = plan.active_step()
            if active and (
                context.intent == IntentType.TOOL_FEEDBACK
                or any(m.role == MessageRole.TOOL for m in context.messages)
            ):
                summary = EpisodicSummary(
                    task_id=active.task_id,
                    summary_text=f"Completed {active.title}",
                    touched_files=tuple(context.target_files),
                )
                active.mark_completed(summary)
                self._fold_completed_history(context, summary)

                nxt = plan.next_ready_step()
                if nxt is not None:
                    nxt.mark_in_progress()

                await self._state_store.save_task_plan(context.session_id, plan)
                await self._emit_telemetry(context.session_id, "EPISODIC_STEP_FOLDED", active.task_id)

        elif plan is None and context.intent == IntentType.COMPLEX_DAG:
            plan = self._decompose_goal(context)
            await self._state_store.save_task_plan(context.session_id, plan)
            await self._emit_telemetry(context.session_id, "TASK_PLAN_CREATED", plan.plan_id)

        context.task_plan = plan
        return context

    def _decompose_goal(self, context: ContextT) -> TaskPlan:
        """Decomposes a complex goal into an ordered DAG of SubTasks."""
        goal = context.transpiled_prompt.strip() or context.raw_user_prompt.strip()
        matches = _STEP_PATTERN.findall(goal)
        plan = TaskPlan(plan_id=f"plan_{context.session_id}", goal=goal)

        if len(matches) >= 2:
            prev_id: str | None = None
            for idx, raw_step in enumerate(matches, 1):
                tid = f"step_{idx}"
                dep = (prev_id,) if prev_id else ()
                st = TaskStatus.IN_PROGRESS if idx == 1 else TaskStatus.PENDING
                step = SubTask(
                    task_id=tid,
                    title=raw_step.strip(),
                    description=raw_step.strip(),
                    target_files=tuple(context.target_files),
                    depends_on=dep,
                    status=st,
                )
                plan.add_step(step)
                prev_id = tid
        else:
            s1 = SubTask("step_1", "Inspect dependencies", "Analyze code contracts", tuple(context.target_files), (), TaskStatus.IN_PROGRESS)
            s2 = SubTask("step_2", "Apply code modifications", "Implement solution", tuple(context.target_files), ("step_1",), TaskStatus.PENDING)
            s3 = SubTask("step_3", "Verify syntax and tests", "Validate changes", (), ("step_2",), TaskStatus.PENDING)
            plan.add_step(s1)
            plan.add_step(s2)
            plan.add_step(s3)

        return plan

    def _fold_completed_history(self, context: ContextT, summary: EpisodicSummary) -> None:
        """Compresses granular tool messages of completed step into an episodic fold."""
        folded: list[ChatMessage] = []
        replaced = False
        for msg in context.messages:
            if msg.role == MessageRole.TOOL or "<read_file_result" in msg.content or "<write_file_result" in msg.content:
                if not replaced:
                    folded_text = f"{FOLDED_MARKER} ({summary.task_id}) {summary.summary_text}]"
                    folded.append(ChatMessage(role=MessageRole.ASSISTANT, content=folded_text))
                    replaced = True
            else:
                folded.append(msg)
        context.messages = folded

    async def _emit_telemetry(self, session_id: str, event_type: str, item_id: str) -> None:
        if self._telemetry_sink is not None:
            await self._telemetry_sink.emit(
                TelemetryEvent(
                    event_type=event_type,
                    session_id=session_id,
                    stage_name=self.stage_name,
                    payload={"item_id": item_id},
                )
            )
