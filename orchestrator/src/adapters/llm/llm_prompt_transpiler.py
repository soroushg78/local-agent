"""Bilingual Persian-to-English technical prompt transpiler adapter (Section 5.2)."""

from __future__ import annotations

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.prompt_transpiler_port import TranspiledPrompt

_TRANSPILER_SYSTEM_PROMPT = (
    "You are a precision technical prompt translator for a coding agent.\n"
    "Translate the user's Persian (or mixed Persian/English) software engineering request "
    "into a crisp, unambiguous English engineering specification.\n"
    "STRICT RULES:\n"
    "1. Preserve 100% of file paths, symbol names, identifiers, CLI commands, and code blocks verbatim.\n"
    "2. Do NOT answer the request or write code — ONLY output the translated English instruction.\n"
    "3. Output plain text with zero preamble, quotes, or meta-commentary."
)


class LlmPromptTranspilerAdapter:
    """Implements IPromptTranspiler using a fast deterministic ILLMProvider completion."""

    def __init__(
        self,
        llm_provider: ILLMProvider,
        *,
        max_tokens: int = 300,
    ) -> None:
        self._llm = llm_provider
        self._config = LLMGenerationConfig(
            temperature=0.0,
            max_tokens=max_tokens,
            repeat_penalty=1.0,
        )

    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        """Translates Persian prompts to crisp English; passes pure English through untouched."""
        stripped = raw_prompt.strip()
        if not stripped:
            raise TranspilationError(raw_prompt, "Prompt cannot be empty.")

        probe = ChatMessage(role=MessageRole.USER, content=stripped)
        if not probe.contains_persian():
            return TranspiledPrompt(
                original_text=raw_prompt,
                english_spec=stripped,
                was_translated=False,
                detected_language="en",
            )

        messages = (
            ChatMessage(role=MessageRole.SYSTEM, content=_TRANSPILER_SYSTEM_PROMPT),
            ChatMessage(role=MessageRole.USER, content=stripped),
        )
        try:
            translated = (await self._llm.complete(messages, config=self._config)).strip()
        except Exception as exc:
            raise TranspilationError(raw_prompt, str(exc)) from exc

        if not translated:
            raise TranspilationError(raw_prompt, "Transpiler returned empty output.")

        return TranspiledPrompt(
            original_text=raw_prompt,
            english_spec=translated,
            was_translated=True,
            detected_language="fa",
        )
