"""Stage 1: IDE History Sanitizer Stage."""

from __future__ import annotations

import re

from typing import TypeVar

from src.application.context.pipeline_context import PipelineContext
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage

_PATH_TAG_RE = re.compile(r"<path>\s*(.*?)\s*</path>", re.DOTALL | re.IGNORECASE)
_FOLDER_CONTENT_RE = re.compile(
    r"(<folder_content\b[^>]*>)(.*?)(</folder_content>)",
    re.DOTALL | re.IGNORECASE,
)
_ENV_DETAILS_RE = re.compile(r"<environment_details>.*?</environment_details>", re.DOTALL | re.IGNORECASE)
_WORKSPACE_FILES_RE = re.compile(
    r"(# Current Workspace Directory \([^)]+\) Files\s*\n)(.*?)(?=\n# [A-Z]|\Z)",
    re.DOTALL,
)
_READ_RESULT_RE = re.compile(
    r"<read_file_result(?:\s+[^>]*?path=[\"'](?P<attr_path>[^\"']+)[\"'])?[^>]*>(?P<body>.*?)</read_file_result>",
    re.DOTALL | re.IGNORECASE,
)
_FILE_PATH_CANDIDATE_RE = re.compile(
    r"\b([a-zA-Z0-9_\-./\\]+/[a-zA-Z0-9_\-.]+\.[a-zA-Z0-9_]+|[a-zA-Z0-9_\-]+\.(?:blade\.php|[a-zA-Z]{1,10}))\b"
)
_TRACEBACK_RE = re.compile(
    r"(Traceback \(most recent call last\):.*?(?:[A-Za-z0-9_.]+(?:Error|Exception)[^\n]*|\Z))",
    re.DOTALL,
)
_STACK_MARKERS = (
    "Traceback (most recent call last):",
    "panic:",
    "goroutine ",
    '  File "',
    "    at ",
    "Fatal error:",
    "Exception in thread",
)


def _is_stack_trace(content: str) -> bool:
    return any(marker in content for marker in _STACK_MARKERS)


def _truncate_stack_trace_text(text: str, max_lines: int) -> str:
    lines = text.splitlines()
    if len(lines) > max_lines:
        truncated_count = len(lines) - 8
        retained = lines[:3] + [f"[... truncated {truncated_count} stack trace lines ...]"] + lines[-5:]
        return "\n".join(retained)
    return text


class IdeHistorySanitizerStage(IPipelineStage):
    """Sanitizes conversation history by compacting stale file dumps and truncating stack traces."""

    def __init__(
        self,
        *,
        max_file_dump_lines: int = 40,
        max_stack_trace_lines: int = 15,
    ) -> None:
        self._max_file_dump_lines = max_file_dump_lines
        self._max_stack_trace_lines = max_stack_trace_lines

    @property
    def stage_name(self) -> str:
        return "Stage 1: IdeHistorySanitizerStage"

    def _compact_read_results(self, content: str) -> str:
        def _repl(match: re.Match[str]) -> str:
            body = match.group("body") or ""
            attr_path = match.group("attr_path")
            path_tag_match = _PATH_TAG_RE.search(body)
            path = attr_path or (path_tag_match.group(1).strip() if path_tag_match else None) or "file"
            body_lines = [ln for ln in body.strip().splitlines() if not _PATH_TAG_RE.search(ln)]
            count = len(body_lines)
            if count > self._max_file_dump_lines:
                return f"[File content compacted: {path} ({count} lines)]"
            return match.group(0)

        return _READ_RESULT_RE.sub(_repl, content)

    def _compact_raw_file_content(self, content: str, msg_name: str | None) -> str:
        lines = content.strip().splitlines()
        count = len(lines)
        if count > self._max_file_dump_lines:
            if _is_stack_trace(content):
                return content
            path = msg_name
            if not path:
                path_match = _PATH_TAG_RE.search(content)
                if path_match:
                    path = path_match.group(1).strip()
            if not path:
                for first_line in lines[:5]:
                    candidate = _FILE_PATH_CANDIDATE_RE.search(first_line)
                    if candidate:
                        cand_path = candidate.group(1)
                        if cand_path.lower() not in ("e.g.", "i.e.", "etc."):
                            path = cand_path
                            break
            if not path:
                return content
            return f"[File content compacted: {path} ({count} lines)]"
        return content

    def _truncate_stack_traces(self, content: str) -> str:
        def _repl(match: re.Match[str]) -> str:
            return _truncate_stack_trace_text(match.group(0), self._max_stack_trace_lines)

        truncated = _TRACEBACK_RE.sub(_repl, content)
        if truncated == content and _is_stack_trace(content):
            return _truncate_stack_trace_text(content, self._max_stack_trace_lines)
        return truncated

    def _compact_environment_details(self, content: str, *, full_compact: bool) -> str:
        def _repl(match: re.Match[str]) -> str:
            block = match.group(0)
            lines = block.splitlines()
            if full_compact and len(lines) > 20:
                return "<environment_details>\n[Environment details omitted for context budget. Use list_files if needed.]\n</environment_details>"

            def _trim_tree(tree_m: re.Match[str]) -> str:
                tree_lines = [ln for ln in tree_m.group(2).splitlines() if ln.strip()]
                if len(tree_lines) > 20:
                    return f"{tree_m.group(1)}[Workspace file tree omitted ({len(tree_lines)} entries). Use list_files tool if needed.]\n"
                return tree_m.group(0)

            return _WORKSPACE_FILES_RE.sub(_trim_tree, block)

        return _ENV_DETAILS_RE.sub(_repl, content)

    def _compact_folder_content(self, content: str) -> str:
        def _repl(match: re.Match[str]) -> str:
            inner = match.group(2)
            lines = inner.splitlines()
            if len(lines) > 60:
                return f"{match.group(1)}\n[Folder dump compacted ({len(lines)} lines) for context budget. Use list_files/read_file on the mentioned path.]\n{match.group(3)}"
            return match.group(0)

        return _FOLDER_CONTENT_RE.sub(_repl, content)

    def _sanitize_content(self, content: str, msg_name: str | None) -> str:
        step0 = self._compact_environment_details(content, full_compact=True)
        step0b = self._compact_folder_content(step0)
        step1 = self._compact_read_results(step0b)
        if "<read_file_result" in content.lower():
            step2 = step1
        else:
            step2 = self._compact_raw_file_content(step1, msg_name)
        return self._truncate_stack_traces(step2)

    @staticmethod
    def _find_last_user_index(messages: list[ChatMessage]) -> int | None:
        for idx in range(len(messages) - 1, -1, -1):
            if messages[idx].role == MessageRole.USER:
                return idx
        return None

    async def execute(self, context: ContextT) -> ContextT:
        """Sanitizes older conversation turns while protecting the active turn."""
        if not context.messages:
            setattr(context, "history_sanitized", True)
            return context

        last_user_idx = self._find_last_user_index(context.messages)
        cutoff_idx = last_user_idx if last_user_idx is not None else len(context.messages) - 1

        sanitized_messages: list[ChatMessage] = []
        for i, msg in enumerate(context.messages):
            if msg.role == MessageRole.SYSTEM:
                sanitized_messages.append(msg)
            elif i >= cutoff_idx or "<user_message>" in msg.content.lower():
                compacted = self._compact_folder_content(self._compact_environment_details(msg.content, full_compact=False))
                sanitized_messages.append(msg.with_content(compacted) if compacted != msg.content else msg)
            else:
                sanitized_content = self._sanitize_content(msg.content, msg.name)
                sanitized_messages.append(msg.with_content(sanitized_content))

        context.messages = sanitized_messages
        setattr(context, "history_sanitized", True)
        return context
