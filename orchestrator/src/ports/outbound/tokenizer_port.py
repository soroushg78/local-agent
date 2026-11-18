"""Outbound port contract for exact target-model tokenization."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from src.domain.entities.chat_message import ChatMessage


@runtime_checkable
class ITokenizer(Protocol):
    """Port interface for exact token counting via the inference engine (e.g., /tokenize)."""

    async def count_tokens(self, text: str) -> int:
        """Returns the exact token count of raw text using the active model's tokenizer."""
        ...

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        """Returns total token count for an ordered list of ChatMessages including framing."""
        ...
