"""Unit and integration tests for Phase 11 HybridAstStreamGuard & MicroRepairService."""

from collections.abc import AsyncIterator, Sequence
import pytest
from unittest.mock import AsyncMock

from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
from src.application.stream.ast_stream_guard import HybridAstStreamGuard
from src.application.stream.micro_repair_service import MicroRepairService
from src.application.stream.xml_tag_detector import TagEventType, XmlTagDetector
from src.domain.entities.chat_message import ChatMessage
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent


class MockRepairLLM(ILLMProvider):
    """Stub LLM returning fixed code for micro-repair tests."""

    def __init__(self, repaired_code: str) -> None:
        self.repaired_code = repaired_code
        self.call_count = 0

    async def complete(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> str:
        self.call_count += 1
        return self.repaired_code

    async def stream_chat(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> AsyncIterator[str]:
        yield self.repaired_code


def test_xml_tag_detector_events() -> None:
    detector = XmlTagDetector()
    stream_chunks = [
        "Let me think first.\n",
        "<thinking>Deciding on",
        " architecture</thinking>\nNow writing code:\n",
        '<write_to_file path="pkg/app.go">\n',
        "package main\n\nfunc main() {}\n",
        "</write_to_file>\nFinished.",
    ]

    all_events = []
    for chunk in stream_chunks:
        all_events.extend(detector.feed(chunk))

    types = [ev.event_type for ev in all_events]
    assert TagEventType.TEXT in types
    assert TagEventType.THINKING in types
    assert TagEventType.CODE_START in types
    assert TagEventType.CODE_CHUNK in types
    assert TagEventType.CODE_END in types

    code_start = [ev for ev in all_events if ev.event_type == TagEventType.CODE_START][0]
    assert code_start.target_path == "pkg/app.go"
    assert code_start.tag_name == "write_to_file"


@pytest.mark.asyncio
async def test_micro_repair_service_fixes_syntax() -> None:
    parser = TreeSitterAdapter()
    broken_go = "package main\n\nfunc main( {\n    println(1)\n}\n"
    valid_go = "package main\n\nfunc main() {\n    println(1)\n}\n"

    # Verify broken code fails
    check = parser.validate_syntax("go", broken_go)
    assert not check.is_valid

    llm = MockRepairLLM(repaired_code=valid_go)
    repair_service = MicroRepairService(llm, parser)

    fixed_code, is_valid = await repair_service.repair_code(
        file_path="main.go",
        broken_code=broken_go,
        language="go",
        syntax_error=check,
    )

    assert is_valid is True
    assert fixed_code.strip() == valid_go.strip()
    assert llm.call_count == 1


@pytest.mark.asyncio
async def test_hybrid_ast_stream_guard_repairs_broken_go_stream() -> None:
    parser = TreeSitterAdapter()
    broken_go = "package main\n\nfunc Broken( {\n    return\n}\n"
    fixed_go = "package main\n\nfunc Broken() {\n    return\n}\n"

    llm = MockRepairLLM(repaired_code=fixed_go)
    telemetry = AsyncMock(spec=ITelemetrySink)
    repair_service = MicroRepairService(llm, parser, telemetry_sink=telemetry)
    guard = HybridAstStreamGuard(parser, repair_service, telemetry_sink=telemetry)

    async def _mock_stream() -> AsyncIterator[str]:
        chunks = [
            "<thinking>I need to fix the handler</thinking>",
            "Here is the code:\n",
            '<write_to_file path="server.go">',
            "package main\n\n",
            "func Broken( {\n",
            "    return\n}\n",
            "</write_to_file>",
            "\nDone!",
        ]
        for c in chunks:
            yield c

    output_chunks: list[str] = []
    async for item in guard.intercept_stream(_mock_stream()):
        output_chunks.append(item)

    full_output = "".join(output_chunks)
    assert "<thinking>I need to fix the handler</thinking>" in full_output
    assert "Here is the code:\n" in full_output
    assert "Done!" in full_output

    # Crucial assertion: Broken code was repaired to valid syntax!
    assert "func Broken( {" not in full_output
    assert "func Broken() {" in full_output
    assert '<write_to_file path="server.go">' in full_output
    assert "</write_to_file>" in full_output

    # Verify telemetry emission
    telemetry.emit.assert_awaited()
    repaired_events = [
        call[0][0] for call in telemetry.emit.call_args_list if call[0][0].event_type == "CODE_SYNTAX_REPAIRED"
    ]
    assert len(repaired_events) == 1
    assert repaired_events[0].payload["file_path"] == "server.go"
