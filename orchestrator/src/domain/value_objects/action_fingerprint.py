"""Deterministic SHA-256 action fingerprint value object for loop detection (Stage 8)."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import re

_WHITESPACE_RE = re.compile(r"\s+")
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


@dataclass(frozen=True, slots=True)
class ActionFingerprint:
    """Immutable SHA-256 fingerprint identifying a normalized agent tool action.

    Formula (ARCHITECTURE.md Section 5.5):
        SHA256(tool_name + target_file + normalized_content_hash)
    """

    digest: str
    tool_name: str
    target_file: str

    def __post_init__(self) -> None:
        if not self.tool_name.strip():
            raise ValueError("tool_name must not be empty.")
        if not _HEX64_RE.match(self.digest):
            raise ValueError("digest must be a 64-character lowercase SHA-256 hex string.")

    @classmethod
    def from_action(
        cls,
        *,
        tool_name: str,
        target_file: str,
        raw_content: str,
    ) -> ActionFingerprint:
        """Creates a deterministic ActionFingerprint from raw tool execution inputs."""
        norm_tool = tool_name.strip().lower()
        if not norm_tool:
            raise ValueError("tool_name must not be empty.")

        norm_target = target_file.strip().replace("\\", "/").lower()
        norm_content = _WHITESPACE_RE.sub(" ", raw_content.strip())
        content_hash = hashlib.sha256(norm_content.encode("utf-8")).hexdigest()

        composite = f"{norm_tool}|{norm_target}|{content_hash}"
        digest = hashlib.sha256(composite.encode("utf-8")).hexdigest()

        return cls(
            digest=digest,
            tool_name=norm_tool,
            target_file=norm_target,
        )

    def short(self, length: int = 12) -> str:
        """Returns a compact prefix of the hex digest for logging and HUD display."""
        return self.digest[:length]
