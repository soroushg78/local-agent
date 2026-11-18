"""Outbound port contract for AST Black-Box contract extraction and syntax validation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from src.domain.entities.code_contract import FileContract


@dataclass(frozen=True, slots=True)
class SyntaxCheckResult:
    """Outcome of AST syntax validation on a generated code block."""

    is_valid: bool
    error_message: str | None = None
    line: int | None = None
    column: int | None = None


@runtime_checkable
class ICodeParser(Protocol):
    """Port interface for multi-language AST parsing (e.g., tree-sitter >= 0.23).

    Intentionally synchronous because tree-sitter parsing is a fast, local,
    CPU-bound C-extension operation with no network or disk I/O overhead.
    """

    def extract_contract(self, file_path: str, source_code: str) -> FileContract:
        """Extracts a Black-Box FileContract stripping all function/method bodies."""
        ...

    def extract_imports(self, file_path: str, source_code: str) -> list[str]:
        """Extracts raw import/use/require paths referenced by source_code."""
        ...

    def validate_syntax(self, language: str, source_code: str) -> SyntaxCheckResult:
        """Checks source_code for syntax errors in the specified language."""
        ...

    def supports_extension(self, extension: str) -> bool:
        """Returns True if this parser supports the given file extension."""
        ...
