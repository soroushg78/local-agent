"""ChatMessage entity and Roo Code XML tool-call representation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import re

_PERSIAN_CHAR_RE = re.compile(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]")
_ROO_TOOL_TAGS = (
    "read_file",
    "write_to_file",
    "apply_diff",
    "execute_command",
    "search_files",
    "list_files",
    "ask_followup_question",
    "attempt_completion",
)
_XML_TOOL_RE = re.compile(
    r"<(" + "|".join(_ROO_TOOL_TAGS) + r")>(.*?)</\1>",
    re.DOTALL,
)
_XML_PATH_RE = re.compile(r"<path>\s*(.*?)\s*</path>", re.DOTALL)


class MessageRole(StrEnum):
    """Standard conversation roles compatible with OpenAI chat completions."""

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


@dataclass(frozen=True, slots=True)
class XmlToolCall:
    """Represents a parsed Roo Code XML tool invocation embedded in message text."""

    tag_name: str
    raw_body: str
    target_path: str | None = None

    def __post_init__(self) -> None:
        if not self.tag_name.strip():
            raise ValueError("tag_name must not be empty.")


@dataclass(frozen=True, slots=True)
class ChatMessage:
    """Immutable conversation message entity used across all pipeline stages."""

    role: MessageRole
    content: str
    name: str | None = None
    tool_calls: tuple[XmlToolCall, ...] = ()
    openai_tool_calls: tuple[dict[str, object], ...] = ()
    tool_call_id: str | None = None

    def contains_persian(self) -> bool:
        """Returns True if message content contains Persian/Arabic Unicode characters."""
        return bool(_PERSIAN_CHAR_RE.search(self.content))

    def extract_xml_tool_calls(self) -> tuple[XmlToolCall, ...]:
        """Extracts all Roo Code XML tool blocks and optional <path> targets from content."""
        found: list[XmlToolCall] = []
        for match in _XML_TOOL_RE.finditer(self.content):
            tag_name = match.group(1)
            raw_body = match.group(2).strip()
            path_match = _XML_PATH_RE.search(raw_body)
            target_path = path_match.group(1).strip() if path_match else None
            found.append(
                XmlToolCall(
                    tag_name=tag_name,
                    raw_body=raw_body,
                    target_path=target_path,
                )
            )
        return tuple(found)

    def with_content(self, new_content: str) -> ChatMessage:
        """Returns a new immutable ChatMessage with replaced content."""
        return ChatMessage(
            role=self.role,
            content=new_content,
            name=self.name,
            tool_calls=self.tool_calls,
            openai_tool_calls=self.openai_tool_calls,
            tool_call_id=self.tool_call_id,
        )

    def with_extracted_tools(self) -> ChatMessage:
        """Returns a copy of this message with `tool_calls` populated from XML tags."""
        return ChatMessage(
            role=self.role,
            content=self.content,
            name=self.name,
            tool_calls=self.extract_xml_tool_calls(),
            openai_tool_calls=self.openai_tool_calls,
            tool_call_id=self.tool_call_id,
        )
