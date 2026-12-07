"""Unit and integration tests for Phase 10 CircuitBreakerGuardStage and KvAlignedPromptCompiler."""

from collections.abc import Sequence
import pytest
from unittest.mock import AsyncMock

from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
from src.application.context.pipeline_context import PipelineContext
from src.application.stages.s8_circuit_breaker import LOOP_WARNING_MSG, CircuitBreakerGuardStage
from src.application.stages.s9_prompt_compiler import KvAlignedPromptCompiler
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import FileContract, MethodSignature
from src.domain.entities.doc_chunk import DocChunk
from src.domain.entities.task_node import EpisodicSummary, SubTask, TaskPlan, TaskStatus
from src.domain.exceptions.domain_exceptions import CircuitOpenError
from src.domain.value_objects.intent_type import TechStack
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent
from src.ports.outbound.tokenizer_port import ITokenizer


class MockTokenizer(ITokenizer):
    """Deterministic in-memory tokenizer for testing."""

    async def count_tokens(self, text: str) -> int:
        return len(text.split()) if text.strip() else 0

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        total = 0
        for m in messages:
            total += 4 + await self.count_tokens(m.content)
        return total + 2 if messages else 0


@pytest.mark.asyncio
async def test_circuit_breaker_lifecycle_and_error() -> None:
    store = RedisStateAdapter(in_memory=True)
    telemetry = AsyncMock(spec=ITelemetrySink)
    stage = CircuitBreakerGuardStage(store, telemetry_sink=telemetry, max_repeats=3)

    tool_msg = ChatMessage(
        role=MessageRole.ASSISTANT,
        content='<write_to_file path="auth.go">package auth\nfunc Login() {}</write_to_file>',
    )

    # 1st call: normal count=1
    ctx1 = PipelineContext.create_initial("cb_sess", "Run action", messages=[tool_msg])
    out1 = await stage.execute(ctx1)
    assert out1.temperature == 0.2
    assert not any(LOOP_WARNING_MSG in m.content for m in out1.messages)

    # 2nd call: warning injected, temperature=0.45, repeat_penalty=1.18
    ctx2 = PipelineContext.create_initial("cb_sess", "Run action", messages=[tool_msg])
    out2 = await stage.execute(ctx2)
    assert out2.temperature == 0.45
    assert out2.repeat_penalty == 1.18
    assert any(LOOP_WARNING_MSG in m.content for m in out2.messages)

    # 3rd call: CircuitOpenError raised
    ctx3 = PipelineContext.create_initial("cb_sess", "Run action", messages=[tool_msg])
    with pytest.raises(CircuitOpenError) as exc_info:
        await stage.execute(ctx3)
    assert exc_info.value.repeat_count == 3


@pytest.mark.asyncio
async def test_prompt_compiler_byte_for_byte_determinism_blocks_1_and_2() -> None:
    tokenizer = MockTokenizer()
    compiler = KvAlignedPromptCompiler(tokenizer)

    fn = MethodSignature(name="GetUser", signature="func GetUser(id int) *User")
    c_b = FileContract("models/b.go", "go", "hash_b", functions=(fn,))
    c_a = FileContract("models/a.go", "go", "hash_a", functions=(fn,))

    # Request 1 (contracts passed in B, A order)
    ctx1 = PipelineContext.create_initial("sess_1", "First request")
    ctx1.dependency_contracts = [c_b, c_a]

    # Request 2 (contracts passed in A, B order)
    ctx2 = PipelineContext.create_initial("sess_2", "Completely different user prompt")
    ctx2.dependency_contracts = [c_a, c_b]

    b1_req1 = compiler.render_block1(ctx1)
    b1_req2 = compiler.render_block1(ctx2)
    assert b1_req1 == b1_req2  # Exact byte-for-byte identity of Block 1

    b2_req1 = compiler.render_block2(ctx1)
    b2_req2 = compiler.render_block2(ctx2)
    assert b2_req1 == b2_req2  # Exact byte-for-byte identity of Block 2 (deterministic sorting)
    assert b2_req1.index("models/a.go") < b2_req1.index("models/b.go")


@pytest.mark.asyncio
async def test_prompt_compiler_full_compilation_and_telemetry() -> None:
    tokenizer = MockTokenizer()
    telemetry = AsyncMock(spec=ITelemetrySink)
    compiler = KvAlignedPromptCompiler(tokenizer, telemetry_sink=telemetry)

    ctx = PipelineContext.create_initial("comp_sess", "Do multi-step task")
    fn = MethodSignature(name="Handle", signature="func Handle()")
    ctx.dependency_contracts = [FileContract("dep.go", "go", "h1", functions=(fn,))]
    ctx.rag_chunks = [DocChunk("chk1", "Goroutine channel docs", "doc.md", TechStack.GOLANG)]

    plan = TaskPlan("p1", "Goal")
    s1 = SubTask("s1", "Step 1", "Desc", (), (), TaskStatus.COMPLETED)
    s1.episodic_summary = EpisodicSummary("s1", "Step 1 done")
    s2 = SubTask("s2", "Step 2", "Desc", (), ("s1",), TaskStatus.IN_PROGRESS)
    plan.add_step(s1)
    plan.add_step(s2)
    ctx.task_plan = plan

    out = await compiler.execute(ctx)
    assert len(out.messages) >= 2
    assert out.messages[0].role == MessageRole.SYSTEM
    sys_content = out.messages[0].content
    assert "[SYSTEM RULES & TOOL CONTRACTS]" in sys_content
    assert "[DEPENDENCY API CONTRACTS]" in sys_content
    assert "[TECHNICAL DOCUMENTATION]" in sys_content
    assert "[TASK PLAN & EPISODIC MEMORY]" in sys_content

    telemetry.emit.assert_awaited_once()
    event: TelemetryEvent = telemetry.emit.call_args[0][0]
    assert event.event_type == "PROMPT_COMPILED"
    assert isinstance(event.payload["block1_tokens"], int)
    assert event.payload["block1_tokens"] > 0
    assert isinstance(event.payload["block2_tokens"], int)
    assert event.payload["block2_tokens"] > 0


@pytest.mark.asyncio
async def test_prompt_compiler_preserves_incoming_ide_system_tools() -> None:
    tokenizer = MockTokenizer()
    compiler = KvAlignedPromptCompiler(tokenizer)
    ide_sys = ChatMessage(
        role=MessageRole.SYSTEM,
        content="Roo Code Tools: <attempt_completion>, <ask_followup_question>, <read_file>",
    )
    user_msg = ChatMessage(role=MessageRole.USER, content="Hello")
    ctx = PipelineContext.create_initial("ide_sess", "Hello", messages=[ide_sys, user_msg])

    out = await compiler.execute(ctx)
    assert out.messages[0].role == MessageRole.SYSTEM
    assert "Roo Code Tools: <attempt_completion>" in out.messages[0].content
    assert "[SYMPHONIC ORCHESTRATOR RULES]" in out.messages[0].content
