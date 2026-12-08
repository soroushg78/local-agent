"""Stage 9: KV-Cache-aligned prompt compilation and token budgeting stage."""

from __future__ import annotations

import asyncio
import logging
from collections.abc import Sequence
from typing import Any

from src.application.stages.s2_prompt_transpiler import _PERSIAN_REPLY_DIRECTIVE
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent
from src.ports.outbound.tokenizer_port import ITokenizer

logger = logging.getLogger(__name__)

DEFAULT_STATIC_SYSTEM = (
    "You are an expert autonomous software engineer operating inside Symphonic Orchestrator.\n"
    "Follow architectural constraints strictly. Produce clean code without unnecessary prose.\n"
    "Never guess or fabricate file contents from filenames alone; after list_files, call read_file on the actual files before analyzing them.\n"
    "When # Tools are provided, always invoke a tool (e.g. list_files, read_file, search_files, attempt_completion, or ask_followup_question if truly needed) and never output bare plain text."
)


class KvAlignedPromptCompiler(IPipelineStage):
    """Stage 9: Arranges prompt blocks from static to dynamic to maximize VRAM KV-cache reuse."""

    def __init__(
        self,
        tokenizer: ITokenizer,
        telemetry_sink: ITelemetrySink | None = None,
        static_system_prompt: str = DEFAULT_STATIC_SYSTEM,
    ) -> None:
        self._tokenizer = tokenizer
        self._telemetry_sink = telemetry_sink
        self._static_system_prompt = static_system_prompt.strip()

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage."""
        return "Stage 9: PromptCompiler"

    def render_block1(self, context: ContextT) -> str:
        """Renders Block 1: Preserves IDE system rules/tool schemas plus static orchestrator rules."""
        lang_rule = "\nRespond to the user in Persian while keeping all code and identifiers in English." if getattr(context, "was_transpiled", False) else ""
        rules = f"{self._static_system_prompt}{lang_rule}"
        incoming_system = "\n\n".join(
            m.content.strip()
            for m in context.messages
            if m.role == MessageRole.SYSTEM and m.content.strip()
        )
        if incoming_system:
            return (
                f"[SYSTEM RULES & TOOL CONTRACTS]\n{incoming_system}\n\n"
                f"[SYMPHONIC ORCHESTRATOR RULES]\n{rules}"
            )
        return f"[SYSTEM RULES & TOOL CONTRACTS]\n{rules}"

    def render_block2(self, context: ContextT) -> str:
        """Renders Block 2: Semi-static black-box API contracts sorted deterministically."""
        if not context.dependency_contracts:
            return ""
        sorted_contracts = sorted(context.dependency_contracts, key=lambda c: c.file_path)
        rendered = "\n\n".join(c.render_black_box() for c in sorted_contracts)
        return f"[DEPENDENCY API CONTRACTS]\n{rendered}"

    def render_block3(self, context: ContextT) -> str:
        """Renders Block 3: Top-3 Hybrid RAG documentation chunks."""
        if not context.rag_chunks:
            return ""
        rendered = "\n\n".join(chunk.render_prompt_block() for chunk in context.rag_chunks[:3])
        return f"[TECHNICAL DOCUMENTATION]\n{rendered}"

    def render_block4(self, context: ContextT) -> str:
        """Renders Block 4: Completed episodic summaries and active subtask directive."""
        if context.task_plan is None:
            return ""
        parts: list[str] = ["[TASK PLAN & EPISODIC MEMORY]"]
        summaries = context.task_plan.completed_summaries()
        if summaries:
            parts.append("Completed Episodes:\n" + "\n".join(s.render() for s in summaries))
        active = context.task_plan.active_step()
        if active:
            parts.append(f"Active Subtask ({active.task_id}): {active.title}\n{active.description}")
        return "\n\n".join(parts)

    async def execute(self, context: ContextT) -> ContextT:
        """Compiles KV-aligned prompt blocks and enforces context token budget."""
        b1 = self.render_block1(context)
        b2 = self.render_block2(context)
        b3 = self.render_block3(context)
        b4 = self.render_block4(context)

        t1, t2, t3, t4 = await asyncio.gather(
            self._tokenizer.count_tokens(b1),
            self._tokenizer.count_tokens(b2),
            self._tokenizer.count_tokens(b3),
            self._tokenizer.count_tokens(b4),
        )

        tools_tok = getattr(context, "tools_tokens", 0)
        max_in = (
            max(0, context.token_budget.total_context - min(context.token_budget.output_reserve, 1536) - tools_tok)
            if tools_tok > 0
            else context.token_budget.max_input_tokens
        )
        if t1 + t2 + t3 + t4 >= max_in and b3:
            for keep in (2, 1, 0):
                b3 = (
                    f"[TECHNICAL DOCUMENTATION]\n"
                    + "\n\n".join(c.render_prompt_block() for c in context.rag_chunks[:keep])
                    if keep > 0 and context.rag_chunks
                    else ""
                )
                t3 = await self._tokenizer.count_tokens(b3) if b3 else 0
                if t1 + t2 + t3 + t4 < max_in:
                    break

        system_parts = [p for p in (b1, b2, b3, b4) if p]
        compiled_system = "\n\n".join(system_parts)

        rem_history_cap = max(0, max_in - (t1 + t2 + t3 + t4))
        non_system_msgs = [m for m in context.messages if m.role != MessageRole.SYSTEM]

        # Always strip old failed plain-text retry echoes from prior turns
        raw_history = list(non_system_msgs)
        is_retry_turn = bool(raw_history and "[ERROR] You did not use a tool" in raw_history[-1].content)
        history: list[ChatMessage] = []
        for idx, m in enumerate(raw_history):
            is_last = idx == len(raw_history) - 1
            if not is_last and m.role == MessageRole.ASSISTANT and not m.openai_tool_calls and not m.tool_calls:
                if idx + 1 < len(raw_history) and "[ERROR] You did not use a tool" in raw_history[idx + 1].content:
                    continue
            if not is_last and m.role == MessageRole.USER and "[ERROR] You did not use a tool" in m.content:
                continue
            if _PERSIAN_REPLY_DIRECTIVE in m.content:
                m = m.with_content(m.content.replace(_PERSIAN_REPLY_DIRECTIVE, ""))
            history.append(m)
        merged_history: list[ChatMessage] = []
        for m in history:
            if merged_history and merged_history[-1].role == MessageRole.USER and m.role == MessageRole.USER:
                merged_history[-1] = merged_history[-1].with_content(f"{merged_history[-1].content}\n\n{m.content}")
            else:
                merged_history.append(m)
        history = merged_history
        if is_retry_turn and history:
            history[-1] = history[-1].with_content(
                history[-1].content
                + '\n\n[CRITICAL: Output ONLY a JSON tool call like {"name": "<tool>", "arguments": {...}}. NEVER output <tool_response> or plain text.]'
            )
        ask_count = 0
        for m in history:
            for tc in m.openai_tool_calls:
                fn = tc.get("function")
                if isinstance(fn, dict) and fn.get("name") == "ask_followup_question":
                    ask_count += 1
                    break
        if ask_count >= 2 and history:
            history[-1] = history[-1].with_content(
                history[-1].content
                + "\n\n[INSTRUCTION: The user already answered your questions. Do NOT call ask_followup_question again. Call attempt_completion with the complete answer (or read_file/list_files if more details are needed) right now.]"
            )
        while len(history) > 1:
            h_tokens = await self._tokenizer.count_messages_tokens(history)
            if h_tokens <= rem_history_cap:
                break
            oversized_idx = next(
                (i for i, m in enumerate(history) if len(m.content) > 1600 and "--- File Contents ---" in m.content),
                None,
            )
            if oversized_idx is not None:
                msg = history[oversized_idx]
                cut_at = msg.content.find("--- File Contents ---")
                kept = msg.content[: cut_at + 900].rstrip()
                history[oversized_idx] = msg.with_content(
                    f"{kept}\n\n[... file contents truncated for context budget; call read_file on individual files if needed ...]"
                )
                continue
            history.pop(0)
            while len(history) > 1 and history[0].role == MessageRole.TOOL:
                history.pop(0)

        t5 = await self._tokenizer.count_messages_tokens(history)
        if tools_tok == 0:
            context.token_budget.validate_usage(block1=t1, block2=t2, block3=t3, block4=t4, block5=t5)

        compiled_messages: list[ChatMessage] = [
            ChatMessage(role=MessageRole.SYSTEM, content=compiled_system)
        ]
        compiled_messages.extend(history)
        context.messages = compiled_messages

        if self._telemetry_sink is not None:
            await self._telemetry_sink.emit(
                TelemetryEvent(
                    event_type="PROMPT_COMPILED",
                    session_id=context.session_id,
                    stage_name=self.stage_name,
                    payload={
                        "block1_tokens": t1,
                        "block2_tokens": t2,
                        "block3_tokens": t3,
                        "block4_tokens": t4,
                        "block5_tokens": t5,
                        "total_input_tokens": t1 + t2 + t3 + t4 + t5,
                    },
                )
            )

        return context
