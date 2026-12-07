"""Fallback parser converting JSON tool-call text from llama-server into OpenAI tool_calls."""

from __future__ import annotations

import json
import re
import uuid
from typing import Any

_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_TOOL_TAG_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL | re.IGNORECASE)


def extract_tool_names(tools: tuple[Any, ...]) -> set[str]:
    """Extracts valid function names from OpenAI tools schema list."""
    names: set[str] = set()
    for tool in tools:
        if isinstance(tool, dict):
            fn = tool.get("function")
            if isinstance(fn, dict) and isinstance(fn.get("name"), str):
                names.add(fn["name"])
    return names


def parse_text_tool_calls(
    text: str,
    allowed_names: set[str],
) -> tuple[list[dict[str, Any]], str]:
    """Parses JSON tool call objects from model text if name matches allowed_names.

    Returns (tool_calls, remaining_text).
    """
    if not text or not allowed_names:
        return [], text

    stripped = text.strip()
    candidates: list[str] = []
    for regex in (_TOOL_TAG_RE, _FENCE_RE):
        candidates.extend(m.group(1) for m in regex.finditer(stripped))
    if not candidates and stripped.startswith("{") and stripped.endswith("}"):
        candidates.append(stripped)

    parsed_calls: list[dict[str, Any]] = []
    for raw_json in candidates:
        try:
            obj = json.loads(raw_json)
        except json.JSONDecodeError:
            continue
        if not isinstance(obj, dict):
            continue
        name = obj.get("name")
        args = obj.get("arguments", {})
        if not isinstance(name, str) or name not in allowed_names:
            continue
        args_str = args if isinstance(args, str) else json.dumps(args, ensure_ascii=False)
        parsed_calls.append(
            {
                "index": len(parsed_calls),
                "id": f"call_{uuid.uuid4().hex[:16]}",
                "type": "function",
                "function": {"name": name, "arguments": args_str},
            }
        )

    if not parsed_calls:
        return [], text
    return parsed_calls, ""
