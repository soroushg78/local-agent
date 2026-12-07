"""Per-prompt markdown trace logger recording every pipeline stage and model thinking."""

from __future__ import annotations

from collections.abc import Sequence
from contextvars import ContextVar, Token
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
import re
import time
import uuid

from src.application.context.pipeline_context import PipelineContext
from src.domain.entities.chat_message import ChatMessage
from src.ports.outbound.llm_provider_port import LLMGenerationConfig

_THINK_RE = re.compile(r"<think>(.*?)</think>", re.DOTALL | re.IGNORECASE)
_REASONING_BUF: ContextVar[list[str] | None] = ContextVar("_symphonic_reasoning_buf", default=None)
_TOOL_CALLS_BUF: ContextVar[list[dict[str, object]] | None] = ContextVar("_symphonic_tool_calls_buf", default=None)


def init_reasoning_buffer() -> tuple[list[str], Token[list[str] | None]]:
    """Activates per-task reasoning and tool_calls buffers for capturing model output."""
    buf: list[str] = []
    _TOOL_CALLS_BUF.set([])
    return buf, _REASONING_BUF.set(buf)


def append_tool_calls(tool_calls: Sequence[dict[str, object]]) -> None:
    """Appends native OpenAI tool_call deltas/objects emitted by llama-server."""
    buf = _TOOL_CALLS_BUF.get()
    if buf is not None and tool_calls:
        buf.extend(tool_calls)


def drain_tool_calls() -> list[dict[str, object]]:
    """Returns and clears any buffered native OpenAI tool_calls."""
    buf = _TOOL_CALLS_BUF.get()
    if not buf:
        return []
    items = list(buf)
    buf.clear()
    return items


def append_reasoning(text: str) -> None:
    """Appends reasoning_content emitted by llama-server into the active trace buffer."""
    buf = _REASONING_BUF.get()
    if buf is not None and text:
        buf.append(text)


def drain_reasoning(buf: list[str] | None = None, token: Token[list[str] | None] | None = None) -> str:
    """Returns accumulated reasoning_content and safely resets the ContextVar."""
    target = buf if buf is not None else _REASONING_BUF.get()
    joined = "".join(target) if target else ""
    if token is not None:
        try:
            _REASONING_BUF.reset(token)
        except ValueError:
            _REASONING_BUF.set(None)
    return joined


def _snapshot_ctx(ctx: PipelineContext) -> dict[str, object]:
    return {
        "intent": ctx.intent.value,
        "stacks": [s.value for s in ctx.active_stacks],
        "target_files": list(ctx.target_files),
        "history_sanitized": ctx.history_sanitized,
        "was_transpiled": ctx.was_transpiled,
        "transpiled_prompt": ctx.transpiled_prompt,
        "contracts": len(ctx.dependency_contracts),
        "rag_count": len(ctx.rag_chunks),
        "msg_count": len(ctx.messages),
        "plan_steps": len(ctx.task_plan.steps) if ctx.task_plan else 0,
    }


@dataclass(slots=True)
class PromptTraceSession:
    """Writes a chronological, human-readable trace file for a single prompt."""

    file_path: Path
    session_id: str
    started_at: float = field(default_factory=time.perf_counter)
    _reasoning_buf: list[str] = field(default_factory=list)
    _reasoning_token: Token[list[str] | None] | None = None
    _finalized: bool = False

    def _append(self, text: str) -> None:
        with self.file_path.open("a", encoding="utf-8") as fh:
            fh.write(text)

    def record_transpilation(self, was_translated: bool, english_spec: str) -> None:
        """Records initial bilingual prompt transpilation result."""
        lines = [
            "## 2. Bilingual Prompt Transpiler (Pre-Pipeline)\n",
            f"- **Translated:** `{was_translated}`\n",
        ]
        if was_translated and english_spec:
            lines.append(f"\n```text\n{english_spec}\n```\n")
        lines.append("\n")
        self._append("".join(lines))

    def record_stage(
        self,
        stage_name: str,
        duration_ms: float,
        before: dict[str, object],
        after: dict[str, object],
        ctx: PipelineContext,
    ) -> None:
        """Records a single pipeline stage's execution, decisions, and RAG/Prompt outputs."""
        buf: list[str] = [f"### {stage_name} (`{duration_ms:.1f} ms`)\n"]
        for key, new_val in after.items():
            if before.get(key) != new_val or key in ("intent", "stacks", "rag_count"):
                buf.append(f"- **{key}:** `{new_val}`\n")

        if "HybridRagRetriever" in stage_name and ctx.rag_chunks:
            buf.append("\n**Retrieved RAG Chunks:**\n")
            for idx, chunk in enumerate(ctx.rag_chunks, start=1):
                preview = chunk.content[:240].replace("\n", " ")
                score = chunk.rerank_score if chunk.rerank_score is not None else chunk.dense_score
                buf.append(
                    f"{idx}. `[{chunk.stack.value}]` `{chunk.source_path}` "
                    f"({chunk.heading or 'root'}) — score `{score:.4f}`\n"
                    f"   > {preview}...\n"
                )

        if "PromptCompiler" in stage_name:
            buf.append(f"\n**Final Compiled Messages ({len(ctx.messages)}):**\n")
            for idx, msg in enumerate(ctx.messages, start=1):
                buf.append(f"\n<details><summary>{idx}. [{msg.role.value}] ({len(msg.content)} chars)</summary>\n\n```text\n{msg.content}\n```\n</details>\n")

        buf.append("\n")
        self._append("".join(buf))

    def record_circuit_breaker(self, reason: str) -> None:
        """Records circuit breaker interception."""
        self._append(f"## Circuit Breaker Tripped\n\n- **Reason:** `{reason}`\n\n")

    def record_token_count(self, prompt_tokens: int) -> None:
        """Records exact prompt token count before LLM inference."""
        self._append(f"## 4. Token Budget Check\n- **Prompt Tokens:** `{prompt_tokens}`\n\n")

    def finalize(
        self,
        output_text: str,
        *,
        completion_tokens: int | None = None,
        llm_duration_ms: float = 0.0,
        error: str | None = None,
    ) -> None:
        """Records model thinking (<think> / reasoning_content), final output, and errors."""
        if self._finalized:
            return
        self._finalized = True

        reasoning_from_api = drain_reasoning(self._reasoning_buf, self._reasoning_token)
        inline_thinks = [m.strip() for m in _THINK_RE.findall(output_text) if m.strip()]
        all_thinking = "\n\n".join(p for p in [reasoning_from_api.strip(), *inline_thinks] if p)
        total_ms = (time.perf_counter() - self.started_at) * 1000.0

        buf = ["## 5. LLM Inference, Thinking & Output\n"]
        buf.append(f"- **LLM Duration:** `{llm_duration_ms:.1f} ms` | **Total Request:** `{total_ms:.1f} ms`\n")
        if completion_tokens is not None:
            buf.append(f"- **Completion Tokens:** `{completion_tokens}`\n")
        if error:
            buf.append(f"- **Error:** `{error}`\n")

        buf.append("\n### Model Thinking / Reasoning\n")
        if all_thinking:
            buf.append(f"```text\n{all_thinking}\n```\n")
        else:
            buf.append("_No explicit `<think>` or `reasoning_content` emitted by the model._\n")

        buf.append("\n### Final Assistant Output\n")
        buf.append(f"```markdown\n{output_text}\n```\n")
        self._append("".join(buf))


class PromptTraceLogger:
    """Factory creating one dedicated trace file per prompt in `log_dir`."""

    def __init__(self, log_dir: str | Path = "logs") -> None:
        self._log_dir = Path(log_dir)

    @property
    def log_dir(self) -> Path:
        return self._log_dir

    def start_trace(
        self,
        *,
        session_id: str,
        model_id: str,
        stream: bool,
        raw_prompt: str,
        incoming_messages: Sequence[ChatMessage],
        gen_config: LLMGenerationConfig,
    ) -> PromptTraceSession:
        """Creates a new trace file and writes header + incoming request payload."""
        self._log_dir.mkdir(parents=True, exist_ok=True)
        now = datetime.now(timezone.utc)
        stamp = now.strftime("%Y-%m-%d_%H-%M-%S")
        safe_sid = re.sub(r"[^a-zA-Z0-9_-]", "", session_id)[:16] or "req"
        file_path = self._log_dir / f"{stamp}_{safe_sid}_{uuid.uuid4().hex[:6]}.md"
        reasoning_buf, reasoning_token = init_reasoning_buffer()

        header = [
            f"# Prompt Execution Trace: `{safe_sid}`\n\n",
            f"- **Timestamp (UTC):** `{now.isoformat()}`\n",
            f"- **Model:** `{model_id}` | **Stream:** `{stream}`\n",
            f"- **Generation Config:** `temp={gen_config.temperature}`, `max_tokens={gen_config.max_tokens}`\n\n",
            "## 1. Incoming Request\n",
            f"- **Messages Received:** `{len(incoming_messages)}`\n\n",
            "**Raw User Prompt:**\n",
            f"```text\n{raw_prompt}\n```\n\n",
            "## 3. Pipeline Stages\n\n",
        ]
        file_path.write_text("".join(header), encoding="utf-8")
        return PromptTraceSession(
            file_path=file_path,
            session_id=safe_sid,
            _reasoning_buf=reasoning_buf,
            _reasoning_token=reasoning_token,
        )


def snapshot_context(ctx: PipelineContext) -> dict[str, object]:
    """Public helper returning a lightweight context snapshot for stage diffing."""
    return _snapshot_ctx(ctx)
