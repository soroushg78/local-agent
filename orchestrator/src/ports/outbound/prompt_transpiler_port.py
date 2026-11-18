"""Outbound port contract for bilingual Persian-to-English technical prompt transpilation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass(frozen=True, slots=True)
class TranspiledPrompt:
    """Result of semantic prompt transpilation (Stage 2)."""

    original_text: str
    english_spec: str
    was_translated: bool
    detected_language: str = "en"

    def __post_init__(self) -> None:
        if not self.english_spec.strip():
            raise ValueError("TranspiledPrompt.english_spec must not be empty.")


@runtime_checkable
class IPromptTranspiler(Protocol):
    """Port interface for translating non-English prompts into crisp English technical specs."""

    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        """Transpiles raw user prompt while preserving file paths, symbols, and code blocks."""
        ...
