"""Stage 2: Bilingual Prompt Transpiler Stage."""

from __future__ import annotations

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler

_PERSIAN_REPLY_DIRECTIVE = (
    "\n\n[Language Instruction: Reason on this English specification, keep all code "
    "and identifiers in English, and write your explanatory text in Persian.]"
)


class BilingualPromptTranspilerStage(IPipelineStage):
    """Transpiles Persian prompts to crisp English specs while passing English directly."""

    def __init__(self, transpiler: IPromptTranspiler) -> None:
        self._transpiler = transpiler

    @property
    def stage_name(self) -> str:
        return "Stage 2: BilingualPromptTranspiler"

    async def execute(self, context: ContextT) -> ContextT:
        """Executes Stage 2 transpilation on the pipeline context."""
        raw_prompt = context.raw_user_prompt.strip()
        if not raw_prompt:
            context.transpiled_prompt = context.raw_user_prompt
            setattr(context, "was_transpiled", False)
            return context

        probe = ChatMessage(role=MessageRole.USER, content=raw_prompt)
        if not probe.contains_persian():
            # Direct pass-through for English/non-Persian prompts
            context.transpiled_prompt = context.raw_user_prompt
            setattr(context, "was_transpiled", False)
            return context

        try:
            result = await self._transpiler.transpile(context.raw_user_prompt)
            context.transpiled_prompt = result.english_spec
            setattr(context, "was_transpiled", result.was_translated)

            if result.was_translated:
                for idx in range(len(context.messages) - 1, -1, -1):
                    if context.messages[idx].role == MessageRole.USER:
                        updated_content = f"{result.english_spec}{_PERSIAN_REPLY_DIRECTIVE}"
                        context.messages[idx] = context.messages[idx].with_content(updated_content)
                        break
        except (TranspilationError, Exception):
            # Graceful fallback to raw prompt on transpilation error
            context.transpiled_prompt = context.raw_user_prompt
            setattr(context, "was_transpiled", False)

        return context
