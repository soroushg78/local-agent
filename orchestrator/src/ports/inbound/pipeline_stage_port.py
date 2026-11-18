"""Inbound port contract for Chain-of-Responsibility pipeline stages (Stages 1-9)."""

from __future__ import annotations

from typing import Protocol, TypeVar, runtime_checkable

from src.domain.entities.chat_message import ChatMessage
from src.domain.entities.code_contract import FileContract
from src.domain.entities.doc_chunk import DocChunk
from src.domain.entities.task_node import TaskPlan
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.domain.value_objects.token_budget import TokenBudget


@runtime_checkable
class IPipelineContext(Protocol):
    """Structural contract for the mutable request state flowing through pipeline stages."""

    session_id: str
    raw_user_prompt: str
    transpiled_prompt: str
    messages: list[ChatMessage]
    intent: IntentType
    active_stacks: list[TechStack]
    target_files: list[str]
    dependency_contracts: list[FileContract]
    rag_chunks: list[DocChunk]
    task_plan: TaskPlan | None
    token_budget: TokenBudget
    temperature: float
    repeat_penalty: float


ContextT = TypeVar("ContextT", bound=IPipelineContext)


@runtime_checkable
class IPipelineStage(Protocol):
    """Unified Chain-of-Responsibility contract implemented by all 9 pipeline stages."""

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage for telemetry and HUD."""
        ...

    async def execute(self, context: ContextT) -> ContextT:
        """Mutates context in-place with this stage's enrichment and returns it for chaining."""
        ...
