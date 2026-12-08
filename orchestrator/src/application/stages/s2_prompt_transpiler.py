"""Stage 2: Bilingual Prompt Transpiler Stage."""

from __future__ import annotations

import re

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler

_PERSIAN_REPLY_DIRECTIVE = "\n\n(Reply in Persian; keep code and identifiers in English.)"
_USER_MSG_RE = re.compile(r"<user_message>(.*?)</user_message>", re.DOTALL | re.IGNORECASE)
_ENV_DETAILS_RE = re.compile(r"\s*<environment_details>.*?</environment_details>\s*", re.DOTALL | re.IGNORECASE)


def _split_user_and_env(raw_prompt: str) -> tuple[str, str]:
    """Extracts core user text separately from IDE <environment_details>."""
    env_matches = _ENV_DETAILS_RE.findall(raw_prompt)
    env_block = "\n".join(e.strip() for e in env_matches if e.strip())
    msg_match = _USER_MSG_RE.search(raw_prompt)
    if msg_match:
        return msg_match.group(1).strip(), env_block
    stripped = _ENV_DETAILS_RE.sub("", raw_prompt).strip()
    return stripped, env_block


class BilingualPromptTranspilerStage(IPipelineStage):
    """Transpiles Persian prompts to crisp English specs while passing English directly."""

    def __init__(self, transpiler: IPromptTranspiler) -> None:
        self._transpiler = transpiler

    @property
    def stage_name(self) -> str:
        return "Stage 2: BilingualPromptTranspiler"

    async def execute(self, context: ContextT) -> ContextT:
        """Executes Stage 2 transpilation on core user text while preserving IDE env details."""
        core_text, env_block = _split_user_and_env(context.raw_user_prompt)
        if not core_text:
            context.transpiled_prompt = context.raw_user_prompt
            setattr(context, "was_transpiled", False)
            return context

        probe = ChatMessage(role=MessageRole.USER, content=core_text)
        if not probe.contains_persian():
            context.transpiled_prompt = core_text
            setattr(context, "was_transpiled", False)
            return context

        try:
            result = await self._transpiler.transpile(core_text)
            context.transpiled_prompt = result.english_spec
            setattr(context, "was_transpiled", result.was_translated)

            if result.was_translated:
                for idx in range(len(context.messages) - 1, -1, -1):
                    msg = context.messages[idx]
                    msg_core, msg_env = _split_user_and_env(msg.content)
                    if msg_core == core_text and (msg.role == MessageRole.USER or "<user_message>" in msg.content.lower()):
                        replacement = f"{result.english_spec}{_PERSIAN_REPLY_DIRECTIVE}"
                        if _USER_MSG_RE.search(msg.content):
                            updated = _USER_MSG_RE.sub(
                                lambda _: f"<user_message>\n{replacement}\n</user_message>",
                                msg.content,
                                count=1,
                            )
                        else:
                            env_suffix = f"\n{msg_env}" if msg_env else (f"\n{env_block}" if env_block else "")
                            updated = f"{replacement}{env_suffix}"
                        context.messages[idx] = msg.with_content(updated)
                        break
        except (TranspilationError, Exception):
            context.transpiled_prompt = core_text
            setattr(context, "was_transpiled", False)

        return context
