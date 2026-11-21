"""Unit and integration tests for Phase 7: Pipeline Stages 5 & 6."""

import pytest
from src.adapters.graph_and_state.in_memory_graph_store import InMemoryGraphStore
from src.application.context.pipeline_context import PipelineContext
from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
from src.application.stages.s2_prompt_transpiler import BilingualPromptTranspilerStage
from src.application.stages.s3_intent_router import SemanticIntentRouterStage
from src.application.stages.s5_contract_harvester import BlackBoxContractHarvesterStage
from src.application.stages.s6_read_interceptor import DependencyReadInterceptorStage, INTERCEPTED_HEADER
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import FileContract, MethodSignature, HIDDEN_BODY_STUB
from src.domain.value_objects.intent_type import IntentType
from src.ports.inbound.pipeline_stage_port import IPipelineStage
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler, TranspiledPrompt


def _make_contract(path: str, lang: str = "go") -> FileContract:
    fn = MethodSignature(name="Run", signature="func Run() error")
    return FileContract(file_path=path, language=lang, content_hash=f"h_{path}", functions=(fn,))


@pytest.mark.asyncio
async def test_stage_5_basic_query_and_empty_targets() -> None:
    store = InMemoryGraphStore()
    await store.upsert_contract(_make_contract("main.go"), ["dep1.go"])
    await store.upsert_contract(_make_contract("dep1.go"), [])
    stage = BlackBoxContractHarvesterStage(store)
    assert isinstance(stage, IPipelineStage)
    assert stage.stage_name == "Stage 5: BlackBoxContractHarvester"

    ctx_empty = PipelineContext.create_initial("s5-empty", "help me")
    res_empty = await stage.execute(ctx_empty)
    assert res_empty.dependency_contracts == []
    assert stage.harvested_count == 0

    ctx = PipelineContext.create_initial("s5-basic", "edit main.go")
    ctx.target_files = ["main.go"]
    res = await stage.execute(ctx)
    assert len(res.dependency_contracts) == 1
    assert res.dependency_contracts[0].file_path == "dep1.go"
    assert stage.harvested_count == 1


@pytest.mark.asyncio
async def test_stage_5_exclusions_and_deduplication() -> None:
    store = InMemoryGraphStore()
    await store.upsert_contract(_make_contract("app.go"), ["shared.go", "dep.go"])
    await store.upsert_contract(_make_contract("shared.go"), ["dep.go"])
    await store.upsert_contract(_make_contract("dep.go"), [])
    stage = BlackBoxContractHarvesterStage(store)

    ctx = PipelineContext.create_initial("s5-dedup", "edit files")
    ctx.target_files = [".\\app.go", "shared.go"]
    res = await stage.execute(ctx)
    assert len(res.dependency_contracts) == 1
    assert res.dependency_contracts[0].file_path == "dep.go"
    assert stage.harvested_count == 1


@pytest.mark.asyncio
async def test_stage_6_target_and_unindexed_passthrough() -> None:
    stage = DependencyReadInterceptorStage()
    assert isinstance(stage, IPipelineStage)
    assert stage.stage_name == "Stage 6: DependencyReadInterceptor"

    raw_target = '<read_file_result path="target.go">\nfunc Target() {}\n</read_file_result>'
    raw_config = '<read_file_result path="config.json">\n{"db": "local"}\n</read_file_result>'
    msgs = [ChatMessage(role=MessageRole.TOOL, content=raw_target), ChatMessage(role=MessageRole.TOOL, content=raw_config)]
    ctx = PipelineContext.create_initial("s6-pass", "edit target.go", messages=msgs)
    ctx.target_files = ["target.go"]
    res = await stage.execute(ctx)
    assert res.messages[0].content == raw_target
    assert res.messages[1].content == raw_config
    assert stage.stubs_served == 0


@pytest.mark.asyncio
async def test_stage_6_interception_and_fallback() -> None:
    store = InMemoryGraphStore()
    await store.upsert_contract(_make_contract("graph_dep.go"), [])
    stage = DependencyReadInterceptorStage(store)

    ctx_dep = _make_contract("ctx_dep.go")
    m1 = ChatMessage(role=MessageRole.TOOL, content='<read_file_result path="ctx_dep.go">\nfunc Secret1() {}\n</read_file_result>')
    m2 = ChatMessage(role=MessageRole.TOOL, content='<read_file><path>graph_dep.go</path>\nfunc Secret2() {}\n</read_file>')
    ctx = PipelineContext.create_initial("s6-intercept", "edit main.go", messages=[m1, m2])
    ctx.target_files = ["main.go"]
    ctx.dependency_contracts = [ctx_dep]

    res = await stage.execute(ctx)
    assert stage.stubs_served == 2
    for msg in res.messages:
        assert INTERCEPTED_HEADER in msg.content
        assert HIDDEN_BODY_STUB in msg.content
        assert "Secret" not in msg.content


@pytest.mark.asyncio
async def test_stage_6_tool_message_and_multiple_reads() -> None:
    stage = DependencyReadInterceptorStage()
    dep_contract = _make_contract("dep.go")
    content_multi = '<read_file_result path="main.go">\nmain_impl\n</read_file_result>\n<read_file_result path="dep.go">\ndep_impl\n</read_file_result>'
    msgs = [
        ChatMessage(role=MessageRole.ASSISTANT, content=content_multi),
        ChatMessage(role=MessageRole.TOOL, content="raw_secret_dep", name="dep.go"),
    ]
    ctx = PipelineContext.create_initial("s6-multi", "edit main.go", messages=msgs)
    ctx.target_files = ["main.go"]
    ctx.dependency_contracts = [dep_contract]

    res = await stage.execute(ctx)
    assert stage.stubs_served == 2
    assert "main_impl" in res.messages[0].content
    assert "dep_impl" not in res.messages[0].content
    assert INTERCEPTED_HEADER in res.messages[0].content
    assert "raw_secret_dep" not in res.messages[1].content
    assert INTERCEPTED_HEADER in res.messages[1].content


class _TestTranspiler(IPromptTranspiler):
    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        return TranspiledPrompt(raw_prompt, "Fix JWT bug in service.go:20", was_translated=True, detected_language="fa")


@pytest.mark.asyncio
async def test_full_pipeline_chaining_s1_through_s6() -> None:
    store = InMemoryGraphStore()
    await store.upsert_contract(_make_contract("service.go"), ["repo.go"])
    await store.upsert_contract(_make_contract("repo.go"), [])

    s1 = IdeHistorySanitizerStage()
    s2 = BilingualPromptTranspilerStage(_TestTranspiler())
    s3 = SemanticIntentRouterStage()
    s5 = BlackBoxContractHarvesterStage(store)
    s6 = DependencyReadInterceptorStage(store)

    old_dump = "\n".join([f"line_{i} = {i}" for i in range(50)])
    msgs = [
        ChatMessage(role=MessageRole.SYSTEM, content="System initialized"),
        ChatMessage(role=MessageRole.TOOL, content=f'<read_file_result path="old.py">\n{old_dump}\n</read_file_result>'),
        ChatMessage(role=MessageRole.TOOL, content='<read_file_result path="repo.go">\nfunc InternalRepo() { secret(); }\n</read_file_result>'),
        ChatMessage(role=MessageRole.USER, content="باگ JWT را در service.go درست کن"),
    ]
    ctx = PipelineContext.create_initial("e2e-m3", "باگ JWT را در service.go درست کن", messages=msgs)

    c1 = await s1.execute(ctx)
    assert "[File content compacted: old.py (50 lines)]" in c1.messages[1].content
    c2 = await s2.execute(c1)
    assert c2.was_transpiled and "service.go:20" in c2.transpiled_prompt
    c3 = await s3.execute(c2)
    assert c3.intent == IntentType.DIRECT_EDIT and "service.go" in c3.target_files
    c5 = await s5.execute(c3)
    assert len(c5.dependency_contracts) == 1 and c5.dependency_contracts[0].file_path == "repo.go"
    c6 = await s6.execute(c5)
    assert s6.stubs_served == 1
    assert "InternalRepo" not in c6.messages[2].content
    assert INTERCEPTED_HEADER in c6.messages[2].content


@pytest.mark.asyncio
async def test_stage_5_and_6_trailing_slash_and_case_fallback() -> None:
    store = InMemoryGraphStore()
    await store.upsert_contract(_make_contract("src/foo.go"), ["dep.go"])
    await store.upsert_contract(_make_contract("src/bar.go"), ["src/foo.go"])
    await store.upsert_contract(_make_contract("dep.go"), [])
    stage5 = BlackBoxContractHarvesterStage(store)

    ctx = PipelineContext.create_initial("s5-slash", "edit")
    ctx.target_files = ["src/bar.go", "src/foo.go/"]
    res5 = await stage5.execute(ctx)
    harvested = [c.file_path for c in res5.dependency_contracts]
    assert "src/foo.go" not in harvested
    assert harvested == ["dep.go"]

    ctx_case = PipelineContext.create_initial("s5-case", "edit")
    ctx_case.target_files = ["SRC/FOO.GO"]
    res_case = await stage5.execute(ctx_case)
    assert [c.file_path for c in res_case.dependency_contracts] == ["dep.go"]

    stage6 = DependencyReadInterceptorStage(store)
    msg = ChatMessage(role=MessageRole.TOOL, content='<read_file_result path="src/foo.go">\nimpl\n</read_file_result>')
    ctx6 = PipelineContext.create_initial("s6-slash", "edit", messages=[msg])
    ctx6.target_files = ["src/foo.go/"]
    res6 = await stage6.execute(ctx6)
    assert "impl" in res6.messages[0].content
    assert stage6.stubs_served == 0

