"""Fallback parser converting JSON tool-call text from llama-server into OpenAI tool_calls."""

from __future__ import annotations

import json
import re
import uuid
from typing import Any

_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_TOOL_TAG_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL | re.IGNORECASE)
_FUNC_TAG_RE = re.compile(
    r"(?:<xml>\s*)?<function\s+name=[\"']([^\"']+)[\"']\s+arguments=([\"'])(.*?)\2\s*/?>\s*(?:</xml>)?",
    re.DOTALL | re.IGNORECASE,
)


def extract_tool_names(tools: tuple[Any, ...]) -> set[str]:
    """Extracts valid function names from OpenAI tools schema list."""
    names: set[str] = set()
    for tool in tools:
        if isinstance(tool, dict):
            fn = tool.get("function")
            if isinstance(fn, dict) and isinstance(fn.get("name"), str):
                names.add(fn["name"])
    return names


def _build_call(index: int, name: str, args: object) -> dict[str, Any]:
    args_str = args if isinstance(args, str) else json.dumps(args, ensure_ascii=False)
    return {
        "index": index,
        "id": f"call_{uuid.uuid4().hex[:16]}",
        "type": "function",
        "function": {"name": name, "arguments": args_str},
    }


def parse_text_tool_calls(
    text: str,
    allowed_names: set[str],
) -> tuple[list[dict[str, Any]], str]:
    """Extracts JSON tool call objects from text (even after prose) if name in allowed_names."""
    if not text or not allowed_names:
        return [], text

    decoder = json.JSONDecoder()
    parsed_calls: list[dict[str, Any]] = []
    spans: list[tuple[int, int]] = []

    for regex in (_TOOL_TAG_RE, _FENCE_RE):
        for m in regex.finditer(text):
            try:
                obj = json.loads(m.group(1))
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict) and isinstance(obj.get("name"), str) and obj["name"] in allowed_names:
                parsed_calls.append(_build_call(len(parsed_calls), obj["name"], obj.get("arguments", {})))
                spans.append((m.start(), m.end()))

    if not parsed_calls:
        for m in _FUNC_TAG_RE.finditer(text):
            fname, fargs = m.group(1).strip(), m.group(3).strip()
            if fname in allowed_names:
                parsed_calls.append(_build_call(len(parsed_calls), fname, fargs or "{}"))
                spans.append((m.start(), m.end()))

    if not parsed_calls:
        idx = 0
        while (pos := text.find("{", idx)) != -1:
            try:
                obj, end_pos = decoder.raw_decode(text, pos)
            except json.JSONDecodeError:
                idx = pos + 1
                continue
            if isinstance(obj, dict) and isinstance(obj.get("name"), str) and obj["name"] in allowed_names:
                parsed_calls.append(_build_call(len(parsed_calls), obj["name"], obj.get("arguments", {})))
                spans.append((pos, end_pos))
                idx = end_pos
            else:
                idx = pos + 1

    if not parsed_calls:
        return [], text

    rem_parts: list[str] = []
    cursor = 0
    for s, e in sorted(spans):
        rem_parts.append(text[cursor:s])
        cursor = e
    rem_parts.append(text[cursor:])
    return parsed_calls, "".join(rem_parts).strip()
