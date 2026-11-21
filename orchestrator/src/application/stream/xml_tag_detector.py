"""Streaming state machine detecting <thinking> and code tags (<write_to_file>, <apply_diff>)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import re

_CODE_TAGS = ("write_to_file", "apply_diff")
_OPEN_TAG_RE = re.compile(
    r"<(thinking|write_to_file|apply_diff)(?:\s+[^>]*path=\"([^\"]+)\"[^>]*)?>",
    re.IGNORECASE,
)
_CLOSE_TAG_RE = re.compile(r"</(thinking|write_to_file|apply_diff)>", re.IGNORECASE)


class TagEventType(StrEnum):
    """Classification of streaming events identified by XmlTagDetector."""

    TEXT = "text"
    THINKING = "thinking"
    CODE_START = "code_start"
    CODE_CHUNK = "code_chunk"
    CODE_END = "code_end"


@dataclass(frozen=True, slots=True)
class TagEvent:
    """Discrete parsed streaming event emitted during delta processing."""

    event_type: TagEventType
    content: str
    tag_name: str | None = None
    target_path: str | None = None


class XmlTagDetector:
    """Stateful streaming detector separating live text/thinking from buffered code blocks."""

    def __init__(self) -> None:
        self._in_code: bool = False
        self._in_thinking: bool = False
        self._active_tag: str | None = None
        self._active_path: str | None = None
        self._buffer: str = ""

    @property
    def is_buffering_code(self) -> bool:
        """Returns True if detector is currently buffering a code block."""
        return self._in_code

    def feed(self, delta: str) -> list[TagEvent]:
        """Ingests a streaming text delta and returns parsed TagEvents."""
        if not delta:
            return []

        self._buffer += delta
        events: list[TagEvent] = []

        while self._buffer:
            if self._in_code:
                assert self._active_tag is not None
                close_tag = f"</{self._active_tag}>"
                idx = self._buffer.lower().find(close_tag.lower())
                if idx != -1:
                    code_piece = self._buffer[:idx]
                    events.append(TagEvent(TagEventType.CODE_CHUNK, code_piece, self._active_tag, self._active_path))
                    events.append(TagEvent(TagEventType.CODE_END, close_tag, self._active_tag, self._active_path))
                    self._buffer = self._buffer[idx + len(close_tag):]
                    self._in_code = False
                    self._active_tag = None
                    self._active_path = None
                else:
                    events.append(TagEvent(TagEventType.CODE_CHUNK, self._buffer, self._active_tag, self._active_path))
                    self._buffer = ""
                break

            if self._in_thinking:
                idx = self._buffer.lower().find("</thinking>")
                if idx != -1:
                    think_piece = self._buffer[:idx + len("</thinking>")]
                    events.append(TagEvent(TagEventType.THINKING, think_piece, "thinking"))
                    self._buffer = self._buffer[idx + len("</thinking>"):]
                    self._in_thinking = False
                else:
                    events.append(TagEvent(TagEventType.THINKING, self._buffer, "thinking"))
                    self._buffer = ""
                break

            open_match = _OPEN_TAG_RE.search(self._buffer)
            if open_match:
                start, end = open_match.span()
                if start > 0:
                    events.append(TagEvent(TagEventType.TEXT, self._buffer[:start]))

                tag_name = open_match.group(1).lower()
                target_path = open_match.group(2)
                matched_raw = self._buffer[start:end]
                self._buffer = self._buffer[end:]

                if tag_name in _CODE_TAGS:
                    self._in_code = True
                    self._active_tag = tag_name
                    self._active_path = target_path
                    events.append(TagEvent(TagEventType.CODE_START, matched_raw, tag_name, target_path))
                elif tag_name == "thinking":
                    self._in_thinking = True
                    events.append(TagEvent(TagEventType.THINKING, matched_raw, "thinking"))
            else:
                events.append(TagEvent(TagEventType.TEXT, self._buffer))
                self._buffer = ""
                break

        return events
