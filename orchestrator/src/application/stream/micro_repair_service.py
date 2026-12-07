"""Micro-repair service automatically fixing AST syntax errors via targeted LLM prompt."""

from __future__ import annotations

from collections.abc import Sequence
import logging
import re

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import FileContract
from src.ports.outbound.code_parser_port import ICodeParser, SyntaxCheckResult
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)

_FENCE_STRIP_RE = re.compile(r"^```[a-zA-Z0-9_-]*\n?(.*?)\n?```$", re.DOTALL)


class MicroRepairService:
    """Invokes LLM once to repair AST syntax errors before delivering code to IDE."""

    def __init__(
        self,
        llm_provider: ILLMProvider,
        code_parser: ICodeParser,
        telemetry_sink: ITelemetrySink | None = None,
    ) -> None:
        self._llm = llm_provider
        self._parser = code_parser
        self._telemetry = telemetry_sink

    async def repair_code(
        self,
        file_path: str,
        broken_code: str,
        language: str,
        syntax_error: SyntaxCheckResult | None = None,
        dependency_contracts: Sequence[FileContract] = (),
    ) -> tuple[str, bool]:
        """Requests single-turn syntax correction and returns (repaired_code, is_valid)."""
        err_msg = syntax_error.error_message if syntax_error else "Syntax error"
        contracts_ctx = ""
        if dependency_contracts:
            rendered = "\n\n".join(c.render_black_box() for c in dependency_contracts)
            contracts_ctx = f"\nDependency Contracts:\n{rendered}\n"
        prompt = (
            f"Fix the syntax error in this {language} file '{file_path}'.\n"
            f"Error details: {err_msg}\n{contracts_ctx}\n"
            f"Code:\n{broken_code}\n\n"
            f"Return ONLY the corrected raw code. No markdown fences, no explanations."
        )

        try:
            resp = await self._llm.complete(
                messages=[ChatMessage(role=MessageRole.USER, content=prompt)],
                config=LLMGenerationConfig(temperature=0.0, max_tokens=2048),
            )
            candidate = resp.strip()
            fence_match = _FENCE_STRIP_RE.match(candidate)
            if fence_match:
                candidate = fence_match.group(1).strip()

            recheck = self._parser.validate_syntax(language, candidate)
            is_repaired = recheck.is_valid

            if self._telemetry is not None:
                await self._telemetry.emit(
                    TelemetryEvent(
                        event_type="MICRO_REPAIR_ATTEMPTED",
                        session_id="stream_repair",
                        stage_name="MicroRepairService",
                        payload={
                            "file_path": file_path,
                            "language": language,
                            "is_success": is_repaired,
                        },
                    )
                )

            logger.info("Micro-repair for %s (%s): %s", file_path, language, "SUCCESS" if is_repaired else "FAILED")
            return (candidate if is_repaired else broken_code, is_repaired)

        except Exception as exc:
            logger.warning("Micro-repair exception for %s: %s", file_path, exc)
            return (broken_code, False)
