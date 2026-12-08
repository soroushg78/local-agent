"""Regression tests for Roo Code integration, env compaction, transpiler bypass, and tool calls."""

from __future__ import annotations

import pytest

from src.application.context.pipeline_context import PipelineContext
from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
from src.application.stages.s2_prompt_transpiler import BilingualPromptTranspilerStage
from src.application.stages.s9_prompt_compiler import KvAlignedPromptCompiler
from src.application.stream.tool_call_parser import parse_text_tool_calls
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.outbound.prompt_transpiler_port import TranspiledPrompt


class _CountingTranspiler:
    def __init__(self) -> None:
        self.calls: list[str] = []

    async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
        self.calls.append(raw_prompt)
        return TranspiledPrompt(raw_prompt, "Inspect app/User.php", was_translated=True, detected_language="fa")


@pytest.mark.asyncio
async def test_s1_compacts_large_workspace_tree_on_active_turn() -> None:
    tree = "\n".join(f"app/File{i}.php" for i in range(30))
    env = (
        "<environment_details>\n"
        "# VSCode Visible Files\napp/User.php\n\n"
        f"# Current Workspace Directory (c:/app) Files\n{tree}\n\n"
        "# Current Mode\n<slug>code</slug>\n"
        "</environment_details>"
    )
    msg = ChatMessage(role=MessageRole.USER, content=f"<user_message>\nFix bug\n</user_message>\n{env}")
    ctx = PipelineContext.create_initial("env-1", msg.content, messages=[msg])

    out = await IdeHistorySanitizerStage().execute(ctx)
    compacted = out.messages[0].content
    assert "# VSCode Visible Files\napp/User.php" in compacted
    assert "# Current Mode\n<slug>code</slug>" in compacted
    assert "[Workspace file tree omitted (30 entries)." in compacted


@pytest.mark.asyncio
async def test_s2_translates_all_persian_and_preserves_env() -> None:
    transpiler = _CountingTranspiler()
    stage = BilingualPromptTranspilerStage(transpiler)

    env = "<environment_details>\n# VSCode Visible Files\napp/User.php\n</environment_details>"
    greeting_ctx = PipelineContext.create_initial("g-1", f"<user_message>\nسلام\n</user_message>\n{env}")
    res_g = await stage.execute(greeting_ctx)
    assert res_g.was_transpiled is True
    assert transpiler.calls == ["سلام"]
    assert "<environment_details>" in res_g.messages[0].content

    tech_ctx = PipelineContext.create_initial("t-1", f"<user_message>\nفایل app/User.php رو بررسی کن\n</user_message>\n{env}")
    res_t = await stage.execute(tech_ctx)
    assert res_t.was_transpiled is True
    assert transpiler.calls == ["سلام", "فایل app/User.php رو بررسی کن"]
    assert "<environment_details>" in res_t.messages[0].content


def test_tool_call_parser_extracts_prose_json_and_xml_function() -> None:
    allowed = {"list_files", "ask_followup_question", "update_todo_list"}

    prose_json = (
        'I will list the files.\n\n{"name": "list_files", "arguments": {"path": "."}}'
    )
    calls1, rem1 = parse_text_tool_calls(prose_json, allowed)
    assert len(calls1) == 1
    assert calls1[0]["function"]["name"] == "list_files"
    assert rem1 == "I will list the files."

    xml_func = '<xml>\n  <function name="ask_followup_question" arguments=\'{"question": "Ready?"}\' />\n</xml>'
    calls2, rem2 = parse_text_tool_calls(xml_func, allowed)
    assert len(calls2) == 1
    assert calls2[0]["function"]["name"] == "ask_followup_question"
    assert rem2 == ""


class _WordTokenizer:
    async def count_tokens(self, text: str) -> int:
        return len(text.split())

    async def count_messages_tokens(self, messages):  # type: ignore[no-untyped-def]
        return sum(len(m.content.split()) + 4 for m in messages)


@pytest.mark.asyncio
async def test_s9_prunes_history_accounting_for_tools_tokens() -> None:
    compiler = KvAlignedPromptCompiler(_WordTokenizer())
    old_user = ChatMessage(role=MessageRole.USER, content=" ".join(["old"] * 40))
    old_asst = ChatMessage(role=MessageRole.ASSISTANT, content=" ".join(["reply"] * 40))
    old_tool = ChatMessage(role=MessageRole.TOOL, content=" ".join(["tool"] * 40))
    new_user = ChatMessage(role=MessageRole.USER, content="Inspect User.php")

    budget = TokenBudget(
        total_context=300,
        output_reserve=50,
        block1_system_cap=80,
        block2_contracts_cap=40,
        block3_rag_cap=40,
        block4_episodic_cap=30,
        block5_history_cap=60,
    )
    ctx = PipelineContext.create_initial(
        "tok-1",
        "Inspect User.php",
        messages=[old_user, old_asst, old_tool, new_user],
        token_budget=budget,
    )
    ctx.tools_tokens = 120

    out = await compiler.execute(ctx)
    assert out.messages[-1].content == "Inspect User.php"
    assert len(out.messages) < 5
