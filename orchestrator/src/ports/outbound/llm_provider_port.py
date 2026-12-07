"""Outbound port contract for LLM inference providers (streaming, completion, JSON schema)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Mapping, Sequence
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from src.domain.entities.chat_message import ChatMessage


@dataclass(frozen=True, slots=True)
class LLMGenerationConfig:
    """Immutable decoding parameters passed to an ILLMProvider call."""

    temperature: float = 0.2
    max_tokens: int = 2048
    repeat_penalty: float = 1.05
    stop_sequences: tuple[str, ...] = ()
    json_schema: Mapping[str, object] | None = None
    tools: tuple[Mapping[str, object], ...] = ()
    tool_choice: object | None = None

    def __post_init__(self) -> None:
        if not 0.0 <= self.temperature <= 2.0:
            raise ValueError("temperature must be between 0.0 and 2.0.")
        if self.max_tokens <= 0:
            raise ValueError("max_tokens must be strictly positive.")
        if self.repeat_penalty <= 0.0:
            raise ValueError("repeat_penalty must be strictly positive.")


@runtime_checkable
class ILLMProvider(Protocol):
    """Port interface for local or remote LLM inference backends (e.g., llama.cpp)."""

    async def complete(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> str:
        """Executes a non-streaming completion request and returns full text output."""
        ...

    # Note (PEP 525 / mypy): Protocol methods returning AsyncIterator must use `def`
    # (not `async def`) so `async def ... yield` adapter generators conform strictly.
    def stream_chat(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> AsyncIterator[str]:
        """Streams generated text deltas asynchronously for SSE delivery."""
        ...
