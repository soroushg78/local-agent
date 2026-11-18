"""Domain-specific exceptions for Symphonic Local Agentic Orchestrator.

Zero external dependencies: pure Python standard library only.
"""

from __future__ import annotations


class DomainError(Exception):
    """Base exception for all Symphonic domain invariant violations."""


class TokenBudgetExceededError(DomainError):
    """Raised when prompt block allocations exceed the configured context window."""

    def __init__(
        self,
        message: str,
        *,
        used_tokens: int,
        max_tokens: int,
        block_name: str = "total",
    ) -> None:
        super().__init__(message)
        self.used_tokens = used_tokens
        self.max_tokens = max_tokens
        self.block_name = block_name


class CircuitOpenError(DomainError):
    """Raised by the anti-loop guard when an action repeats beyond the allowed threshold."""

    def __init__(
        self,
        fingerprint: str,
        repeat_count: int,
        suggested_question: str = (
            "The same action or error has repeated 3 times. "
            "Please provide guidance on how to proceed."
        ),
    ) -> None:
        super().__init__(
            f"Circuit breaker opened for action fingerprint '{fingerprint[:12]}...' "
            f"after {repeat_count} repetitions."
        )
        self.fingerprint = fingerprint
        self.repeat_count = repeat_count
        self.suggested_question = suggested_question


class SyntaxValidationError(DomainError):
    """Raised when generated code fails AST syntax validation."""

    def __init__(
        self,
        *,
        language: str,
        file_path: str,
        error_message: str,
        line: int | None = None,
        column: int | None = None,
    ) -> None:
        location = f" at line {line}, col {column}" if line is not None else ""
        super().__init__(
            f"Syntax validation failed for {language} file '{file_path}'{location}: {error_message}"
        )
        self.language = language
        self.file_path = file_path
        self.error_message = error_message
        self.line = line
        self.column = column


class ContractExtractionError(DomainError):
    """Raised when a source file cannot be parsed into a Black-Box FileContract."""

    def __init__(self, file_path: str, reason: str) -> None:
        super().__init__(f"Failed to extract contract for '{file_path}': {reason}")
        self.file_path = file_path
        self.reason = reason


class TranspilationError(DomainError):
    """Raised when bilingual prompt transpilation fails."""

    def __init__(self, raw_prompt: str, reason: str) -> None:
        super().__init__(f"Prompt transpilation failed: {reason}")
        self.raw_prompt = raw_prompt
        self.reason = reason


class InvalidStateTransitionError(DomainError):
    """Raised when a SubTask attempts an invalid lifecycle state transition."""

    def __init__(self, task_id: str, current_status: str, target_status: str) -> None:
        super().__init__(
            f"Task '{task_id}' cannot transition from '{current_status}' to '{target_status}'."
        )
        self.task_id = task_id
        self.current_status = current_status
        self.target_status = target_status
