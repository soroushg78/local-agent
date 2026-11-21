"""Outbound stream interceptor buffering code, validating syntax, and applying micro-repairs."""

from __future__ import annotations

from collections.abc import AsyncIterator
import logging
from pathlib import Path

from src.application.stream.micro_repair_service import MicroRepairService
from src.application.stream.xml_tag_detector import TagEventType, XmlTagDetector
from src.ports.outbound.code_parser_port import ICodeParser
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)

_EXT_LANG_MAP: dict[str, str] = {
    ".go": "go",
    ".php": "php",
    ".ts": "ts",
    ".tsx": "tsx",
    ".js": "ts",
    ".jsx": "tsx",
}


class HybridAstStreamGuard:
    """Streams thinking/text live while buffering code blocks for Tree-sitter AST validation."""

    def __init__(
        self,
        code_parser: ICodeParser,
        repair_service: MicroRepairService | None = None,
        telemetry_sink: ITelemetrySink | None = None,
    ) -> None:
        self._parser = code_parser
        self._repair = repair_service
        self._telemetry = telemetry_sink

    def _resolve_language(self, path_str: str) -> str:
        suffix = Path(path_str).suffix.lower()
        return _EXT_LANG_MAP.get(suffix, "")

    async def intercept_stream(
        self,
        token_stream: AsyncIterator[str],
        default_target_path: str = "",
    ) -> AsyncIterator[str]:
        """Consumes raw LLM token stream and yields live text and validated/repaired code blocks."""
        detector = XmlTagDetector()
        code_chunks: list[str] = []
        active_tag: str | None = None
        active_path: str = default_target_path

        async for token in token_stream:
            events = detector.feed(token)
            for ev in events:
                if ev.event_type in (TagEventType.TEXT, TagEventType.THINKING):
                    yield ev.content

                elif ev.event_type == TagEventType.CODE_START:
                    active_tag = ev.tag_name
                    active_path = ev.target_path or default_target_path
                    code_chunks = []

                elif ev.event_type == TagEventType.CODE_CHUNK:
                    code_chunks.append(ev.content)

                elif ev.event_type == TagEventType.CODE_END:
                    full_code = "".join(code_chunks)
                    tag_name = active_tag or "write_to_file"
                    lang = self._resolve_language(active_path)

                    if lang and self._parser.supports_extension(Path(active_path).suffix):
                        check = self._parser.validate_syntax(lang, full_code)
                        if not check.is_valid and self._repair is not None:
                            logger.info("AST syntax error in %s, attempting micro-repair...", active_path)
                            repaired, success = await self._repair.repair_code(
                                file_path=active_path,
                                broken_code=full_code,
                                language=lang,
                                syntax_error=check,
                            )
                            if success:
                                full_code = repaired
                                if self._telemetry is not None:
                                    await self._telemetry.emit(
                                        TelemetryEvent(
                                            event_type="CODE_SYNTAX_REPAIRED",
                                            session_id="stream_guard",
                                            stage_name="HybridAstStreamGuard",
                                            payload={"file_path": active_path, "language": lang},
                                        )
                                    )

                    open_tag = f'<{tag_name} path="{active_path}">' if active_path else f"<{tag_name}>"
                    close_tag = f"</{tag_name}>"
                    yield f"{open_tag}{full_code}{close_tag}"

                    code_chunks = []
                    active_tag = None
                    active_path = default_target_path
