"""Pipeline execution context carrier conforming to IPipelineContext."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import FileContract
from src.domain.entities.doc_chunk import DocChunk
from src.domain.entities.task_node import TaskPlan
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.inbound.pipeline_stage_port import IPipelineContext


@dataclass(slots=True)
class PipelineContext:
    """Mutable request state carrier flowing through Chain-of-Responsibility stages."""

    session_id: str
    raw_user_prompt: str
    transpiled_prompt: str
    messages: list[ChatMessage]
    intent: IntentType = IntentType.DIRECT_EDIT
    active_stacks: list[TechStack] = field(default_factory=list)
    target_files: list[str] = field(default_factory=list)
    dependency_contracts: list[FileContract] = field(default_factory=list)
    rag_chunks: list[DocChunk] = field(default_factory=list)
    task_plan: TaskPlan | None = None
    token_budget: TokenBudget = field(default_factory=TokenBudget.default_12k)
    temperature: float = 0.2
    repeat_penalty: float = 1.05
    tools_tokens: int = 0
    history_sanitized: bool = False
    was_transpiled: bool = False

    def __post_init__(self) -> None:
        if not self.session_id or not self.session_id.strip():
            raise ValueError("session_id must not be empty.")

    @classmethod
    def create_initial(
        cls,
        session_id: str,
        raw_prompt: str,
        messages: list[ChatMessage] | None = None,
        token_budget: TokenBudget | None = None,
        temperature: float = 0.2,
        repeat_penalty: float = 1.05,
    ) -> PipelineContext:
        """Factory creating an initialized PipelineContext for an incoming IDE turn."""
        if not session_id or not session_id.strip():
            raise ValueError("session_id must not be empty.")

        if messages is not None:
            initial_messages = list(messages)
        elif raw_prompt.strip():
            initial_messages = [ChatMessage(role=MessageRole.USER, content=raw_prompt)]
        else:
            initial_messages = []

        return cls(
            session_id=session_id.strip(),
            raw_user_prompt=raw_prompt,
            transpiled_prompt=raw_prompt,
            messages=initial_messages,
            intent=IntentType.DIRECT_EDIT,
            active_stacks=[],
            target_files=[],
            dependency_contracts=[],
            rag_chunks=[],
            task_plan=None,
            token_budget=token_budget or TokenBudget.default_12k(),
            temperature=temperature,
            repeat_penalty=repeat_penalty,
            history_sanitized=False,
            was_transpiled=False,
        )

    def add_message(self, message: ChatMessage) -> None:
        """Appends a new ChatMessage to the conversation history."""
        self.messages.append(message)

    def set_intent(self, intent: IntentType) -> None:
        """Updates classified request intent."""
        self.intent = intent

    def to_dict(self) -> dict[str, Any]:
        """Serializes pipeline context into a JSON-serializable dictionary."""
        return {
            "session_id": self.session_id,
            "raw_user_prompt": self.raw_user_prompt,
            "transpiled_prompt": self.transpiled_prompt,
            "messages": [
                {
                    "role": msg.role.value,
                    "content": msg.content,
                    "name": msg.name,
                    "tool_calls": [
                        {
                            "tag_name": tc.tag_name,
                            "raw_body": tc.raw_body,
                            "target_path": tc.target_path,
                        }
                        for tc in msg.tool_calls
                    ],
                }
                for msg in self.messages
            ],
            "intent": self.intent.value,
            "active_stacks": [s.value for s in self.active_stacks],
            "target_files": list(self.target_files),
            "dependency_contracts": [c.file_path for c in self.dependency_contracts],
            "rag_chunks": [c.chunk_id for c in self.rag_chunks],
            "task_plan": (
                {
                    "plan_id": self.task_plan.plan_id,
                    "goal": self.task_plan.goal,
                    "steps_count": len(self.task_plan.steps),
                }
                if self.task_plan
                else None
            ),
            "token_budget": {
                "total_context": self.token_budget.total_context,
                "output_reserve": self.token_budget.output_reserve,
            },
            "temperature": self.temperature,
            "repeat_penalty": self.repeat_penalty,
            "history_sanitized": self.history_sanitized,
            "was_transpiled": self.was_transpiled,
        }

    def to_telemetry_payload(self) -> dict[str, Any]:
        """Formats context summary into a telemetry payload for HUD and Phoenix sinks."""
        return {
            "session_id": self.session_id,
            "intent": self.intent.value,
            "active_stacks": [s.value for s in self.active_stacks],
            "target_files": list(self.target_files),
            "contracts_count": len(self.dependency_contracts),
            "rag_chunks_count": len(self.rag_chunks),
            "messages_count": len(self.messages),
            "history_sanitized": self.history_sanitized,
            "was_transpiled": self.was_transpiled,
            "raw_persian": self.raw_user_prompt if self.was_transpiled else "",
            "transpiled_spec": self.transpiled_prompt if self.was_transpiled else "",
            "token_budget": {
                "total_context": self.token_budget.total_context,
                "output_reserve": self.token_budget.output_reserve,
                "block1_system_cap": self.token_budget.block1_system_cap,
                "block2_contracts_cap": self.token_budget.block2_contracts_cap,
                "block3_rag_cap": self.token_budget.block3_rag_cap,
                "block4_episodic_cap": self.token_budget.block4_episodic_cap,
                "block5_history_cap": self.token_budget.block5_history_cap,
            },
            "temperature": self.temperature,
            "repeat_penalty": self.repeat_penalty,
        }
