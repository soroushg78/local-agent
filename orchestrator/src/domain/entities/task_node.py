"""Task planning and episodic memory folding entities (SubTask, TaskPlan, EpisodicSummary)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum

from src.domain.exceptions.domain_exceptions import InvalidStateTransitionError


class TaskStatus(StrEnum):
    """Lifecycle states of an atomic task step."""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    BLOCKED = "blocked"


_ALLOWED_TRANSITIONS: dict[TaskStatus, frozenset[TaskStatus]] = {
    TaskStatus.PENDING: frozenset({TaskStatus.IN_PROGRESS, TaskStatus.BLOCKED}),
    TaskStatus.IN_PROGRESS: frozenset(
        {TaskStatus.COMPLETED, TaskStatus.FAILED, TaskStatus.BLOCKED}
    ),
    TaskStatus.BLOCKED: frozenset({TaskStatus.PENDING, TaskStatus.IN_PROGRESS}),
    TaskStatus.FAILED: frozenset({TaskStatus.IN_PROGRESS, TaskStatus.PENDING}),
    TaskStatus.COMPLETED: frozenset(),
}


@dataclass(frozen=True, slots=True)
class EpisodicSummary:
    """Compressed memory fold of a completed task step (Block 4 injection)."""

    task_id: str
    summary_text: str
    touched_files: tuple[str, ...] = ()
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.task_id.strip() or not self.summary_text.strip():
            raise ValueError("EpisodicSummary task_id and summary_text must not be empty.")

    def render(self) -> str:
        """Formats this completed episode concisely for Block 4."""
        files_part = f" [files: {', '.join(self.touched_files)}]" if self.touched_files else ""
        return f"- ({self.task_id}) {self.summary_text.strip()}{files_part}"


@dataclass(slots=True)
class SubTask:
    """Atomic unit of work within a linear or DAG task plan."""

    task_id: str
    title: str
    description: str
    target_files: tuple[str, ...] = ()
    depends_on: tuple[str, ...] = ()
    status: TaskStatus = TaskStatus.PENDING
    episodic_summary: EpisodicSummary | None = None

    def __post_init__(self) -> None:
        if not self.task_id.strip() or not self.title.strip():
            raise ValueError("SubTask task_id and title must not be empty.")

    def _transition_to(self, target: TaskStatus) -> None:
        if target not in _ALLOWED_TRANSITIONS[self.status]:
            raise InvalidStateTransitionError(
                task_id=self.task_id,
                current_status=self.status.value,
                target_status=target.value,
            )
        self.status = target

    def mark_in_progress(self) -> None:
        """Marks this step as actively executing."""
        self._transition_to(TaskStatus.IN_PROGRESS)

    def mark_completed(self, summary: EpisodicSummary) -> None:
        """Marks this step completed and attaches its folded episodic summary."""
        if summary.task_id != self.task_id:
            raise ValueError("EpisodicSummary.task_id must match SubTask.task_id.")
        self._transition_to(TaskStatus.COMPLETED)
        self.episodic_summary = summary

    def mark_failed(self) -> None:
        """Marks this step as failed (eligible for retry)."""
        self._transition_to(TaskStatus.FAILED)

    def mark_blocked(self) -> None:
        """Marks this step as blocked pending dependencies or user input."""
        self._transition_to(TaskStatus.BLOCKED)


@dataclass(slots=True)
class TaskPlan:
    """Ordered collection of SubTasks supporting both linear plans and DAG dependencies."""

    plan_id: str
    goal: str
    steps: list[SubTask] = field(default_factory=list)

    def add_step(self, step: SubTask) -> None:
        """Appends a new SubTask while enforcing unique task_id within the plan."""
        if any(existing.task_id == step.task_id for existing in self.steps):
            raise ValueError(f"Duplicate task_id '{step.task_id}' in TaskPlan '{self.plan_id}'.")
        self.steps.append(step)

    def active_step(self) -> SubTask | None:
        """Returns the currently IN_PROGRESS step, if any."""
        for step in self.steps:
            if step.status == TaskStatus.IN_PROGRESS:
                return step
        return None

    def next_ready_step(self) -> SubTask | None:
        """Returns the first PENDING step whose dependencies are all COMPLETED."""
        completed_ids = {
            step.task_id for step in self.steps if step.status == TaskStatus.COMPLETED
        }
        for step in self.steps:
            if step.status == TaskStatus.PENDING and all(
                dep in completed_ids for dep in step.depends_on
            ):
                return step
        return None

    def completed_summaries(self) -> tuple[EpisodicSummary, ...]:
        """Returns all folded episodic summaries in execution order."""
        return tuple(
            step.episodic_summary
            for step in self.steps
            if step.status == TaskStatus.COMPLETED and step.episodic_summary is not None
        )

    def is_complete(self) -> bool:
        """Returns True when all steps in the plan are COMPLETED."""
        return bool(self.steps) and all(
            step.status == TaskStatus.COMPLETED for step in self.steps
        )
