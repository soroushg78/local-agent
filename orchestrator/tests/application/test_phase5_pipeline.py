"""Unit and integration tests for Phase 5 (Pipeline Context and Stages 1-3)."""

from __future__ import annotations

import pytest

from src.application.context.pipeline_context import PipelineContext
from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
from src.application.stages.s2_prompt_transpiler import (
    _PERSIAN_REPLY_DIRECTIVE,
    BilingualPromptTranspilerStage,
)
from src.application.stages.s3_intent_router import SemanticIntentRouterStage
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.ports.inbound.pipeline_stage_port import IPipelineContext, IPipelineStage
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler, TranspiledPrompt


class StubTranspiler(IPromptTranspiler):
    """Stub prompt transpiler for deterministic unit tests."""

    def __init__(self, fail: bool = False, spec: str = "Add login endpoint in auth.go") -> None:
        self.call_count = 0
        self.fail = fail
        self.spec = spec

    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        self.call_count += 1
        if self.fail:
            raise TranspilationError(raw_prompt, "Simulated transpiler timeout")
        return TranspiledPrompt(raw_prompt, self.spec, was_translated=True, detected_language="fa")


def test_pipeline_context_lifecycle_and_serialization() -> None:
    with pytest.raises(ValueError, match="session_id"):
        PipelineContext.create_initial("", "prompt")

    ctx = PipelineContext.create_initial("sess-1", "Initial request")
    assert isinstance(ctx, IPipelineContext)
    assert ctx.raw_user_prompt == "Initial request"
    assert len(ctx.messages) == 1

    ctx.add_message(ChatMessage(role=MessageRole.ASSISTANT, content="Working on it"))
    ctx.set_intent(IntentType.COMPLEX_DAG)
    assert len(ctx.messages) == 2 and ctx.intent == IntentType.COMPLEX_DAG
    d, telem = ctx.to_dict(), ctx.to_telemetry_payload()
    assert d["session_id"] == "sess-1" and d["intent"] == "COMPLEX_DAG"
    assert telem["session_id"] == "sess-1" and "token_budget" in telem


@pytest.mark.asyncio
async def test_stage_1_history_sanitizer_compacting_and_truncation() -> None:
    stage = IdeHistorySanitizerStage()
    assert isinstance(stage, IPipelineStage)

    long_file = "\n".join([f"line_{i} = {i}" for i in range(50)])
    dump_40 = "\n".join([f"line_{i} = {i}" for i in range(40)])
    prose_100 = "\n".join([f"Item {i}: Explanatory text without any code" for i in range(100)])
    long_trace = "Traceback (most recent call last):\n" + "\n".join(
        [f'  File "pkg/mod_{i}.py", line {i}, in run' for i in range(20)]
    ) + "\nRuntimeError: crashed"

    messages = [
        ChatMessage(role=MessageRole.SYSTEM, content="System prompt"),
        ChatMessage(role=MessageRole.TOOL, content=f'<read_file_result path="pkg/old.py">\n{long_file}\n</read_file_result>'),
        ChatMessage(role=MessageRole.TOOL, content=f'<read_file_result path="pkg/foo.py">\n{dump_40}\n</read_file_result>'),
        ChatMessage(role=MessageRole.ASSISTANT, content=prose_100),
        ChatMessage(role=MessageRole.ASSISTANT, content=f"Error log:\n{long_trace}"),
        ChatMessage(role=MessageRole.USER, content="Now fix the active bug"),
        ChatMessage(role=MessageRole.ASSISTANT, content=long_file),
    ]
    ctx = PipelineContext.create_initial("s1", "Now fix the active bug", messages=messages)
    result = await stage.execute(ctx)

    assert result.history_sanitized is True
    assert "[File content compacted: pkg/old.py (50 lines)]" in result.messages[1].content
    assert "[File content compacted" not in result.messages[2].content
    assert result.messages[3].content == prose_100
    assert "[... truncated 14 stack trace lines ...]" in result.messages[4].content
    assert result.messages[5].content == "Now fix the active bug" and result.messages[6].content == long_file


@pytest.mark.asyncio
async def test_stage_2_prompt_transpiler_bilingual_flow() -> None:
    transpiler = StubTranspiler(spec="Implement JWT auth in auth.go")
    stage = BilingualPromptTranspilerStage(transpiler)
    assert isinstance(stage, IPipelineStage)

    ctx_en = PipelineContext.create_initial("en-1", "Add JWT auth in auth.go")
    res_en = await stage.execute(ctx_en)
    assert not res_en.was_transpiled and res_en.transpiled_prompt == "Add JWT auth in auth.go" and transpiler.call_count == 0

    persian_text = "لطفا احراز هویت را در auth.go پیاده‌سازی کن"
    ctx_fa = PipelineContext.create_initial("fa-1", persian_text)
    res_fa = await stage.execute(ctx_fa)
    assert res_fa.was_transpiled and res_fa.transpiled_prompt == "Implement JWT auth in auth.go"
    assert _PERSIAN_REPLY_DIRECTIVE in res_fa.messages[0].content and transpiler.call_count == 1

    failing_stage = BilingualPromptTranspilerStage(StubTranspiler(fail=True))
    res_err = await failing_stage.execute(PipelineContext.create_initial("err-1", persian_text))
    assert not res_err.was_transpiled and res_err.transpiled_prompt == persian_text


@pytest.mark.asyncio
async def test_stage_3_intent_router_classification() -> None:
    stage = SemanticIntentRouterStage()
    assert isinstance(stage, IPipelineStage)

    res_edit = await stage.execute(PipelineContext.create_initial("edit-1", "Fix nil pointer in auth.go:42"))
    assert res_edit.intent == IntentType.DIRECT_EDIT and "auth.go" in res_edit.target_files and TechStack.GOLANG in res_edit.active_stacks

    res_dag = await stage.execute(PipelineContext.create_initial("dag-1", "Build full system architecture with multi-step pipeline"))
    assert res_dag.intent == IntentType.COMPLEX_DAG

    tool_msg = ChatMessage(role=MessageRole.TOOL, content="Command executed successfully")
    res_tool = await stage.execute(PipelineContext.create_initial("tool-1", "Status", messages=[tool_msg]))
    assert res_tool.intent == IntentType.TOOL_FEEDBACK

    attr_tool_msg = ChatMessage(role=MessageRole.ASSISTANT, content='<read_file_result path="app.go">lines</read_file_result>')
    res_attr_tool = await stage.execute(PipelineContext.create_initial("tool-2", "Check output", messages=[attr_tool_msg]))
    assert res_attr_tool.intent == IntentType.TOOL_FEEDBACK

    res_hex = await stage.execute(PipelineContext.create_initial("chat-hex", "Explain what is Hexagonal Architecture"))
    assert res_hex.intent == IntentType.CHAT_QUERY

    res_chat = await stage.execute(PipelineContext.create_initial("chat-1", "Explain how Laravel routing works with blade.php"))
    assert res_chat.intent == IntentType.CHAT_QUERY and TechStack.LARAVEL in res_chat.active_stacks

    res_multi = await stage.execute(PipelineContext.create_initial("multi-1", "Fix bug in app.blade.php, Controller.php, and App.tsx"))
    assert res_multi.intent == IntentType.DIRECT_EDIT
    assert {TechStack.LARAVEL, TechStack.PHP, TechStack.REACT, TechStack.TYPESCRIPT, TechStack.JAVASCRIPT}.issubset(set(res_multi.active_stacks))

    res_py = await stage.execute(PipelineContext.create_initial("py-1", "Implement FastAPI route with Pydantic and Polars in api/main.py"))
    assert res_py.intent == IntentType.DIRECT_EDIT and TechStack.PYTHON in res_py.active_stacks

    res_js = await stage.execute(PipelineContext.create_initial("js-1", "Explain JavaScript fetch streaming in stream.js"))
    assert res_js.intent == IntentType.CHAT_QUERY and TechStack.JAVASCRIPT in res_js.active_stacks

    res_pg = await stage.execute(PipelineContext.create_initial("pg-1", "Optimize PostgreSQL JSONB GIN index query"))
    assert TechStack.POSTGRESQL in res_pg.active_stacks

    res_mongo = await stage.execute(PipelineContext.create_initial("mg-1", "Write MongoDB aggregation pipeline with $lookup"))
    assert TechStack.MONGODB in res_mongo.active_stacks

    res_sql = await stage.execute(PipelineContext.create_initial("sql-1", "Optimize slow query in report.sql"))
    assert {TechStack.POSTGRESQL, TechStack.MYSQL, TechStack.SQLITE}.issubset(set(res_sql.active_stacks))


@pytest.mark.asyncio
async def test_stage_chaining_end_to_end() -> None:
    s1 = IdeHistorySanitizerStage()
    s2 = BilingualPromptTranspilerStage(StubTranspiler(spec="Fix token validation in src/auth.ts"))
    s3 = SemanticIntentRouterStage()

    stale_dump = "\n".join([f"var x_{i} = {i};" for i in range(45)])
    persian_prompt = "لطفا اعتبارسنجی توکن را در src/auth.ts اصلاح کن"

    ctx = PipelineContext.create_initial(
        session_id="chain-e2e",
        raw_prompt=persian_prompt,
        messages=[
            ChatMessage(role=MessageRole.SYSTEM, content="System initialized"),
            ChatMessage(role=MessageRole.ASSISTANT, content=f'<read_file_result path="src/auth.ts">\n{stale_dump}\n</read_file_result>'),
            ChatMessage(role=MessageRole.USER, content=persian_prompt),
        ],
    )

    c1 = await s1.execute(ctx)
    assert c1.history_sanitized is True and "[File content compacted: src/auth.ts (45 lines)]" in c1.messages[1].content
    c2 = await s2.execute(c1)
    assert c2.was_transpiled is True and c2.transpiled_prompt == "Fix token validation in src/auth.ts"
    c3 = await s3.execute(c2)
    assert c3.intent == IntentType.DIRECT_EDIT and "src/auth.ts" in c3.target_files and TechStack.TYPESCRIPT in c3.active_stacks
