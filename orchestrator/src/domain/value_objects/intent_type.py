"""Intent classification and target technology stack value objects."""

from __future__ import annotations

from enum import StrEnum


class IntentType(StrEnum):
    """Semantic classification of an incoming IDE request (Stage 3)."""

    DIRECT_EDIT = "DIRECT_EDIT"
    COMPLEX_DAG = "COMPLEX_DAG"
    TOOL_FEEDBACK = "TOOL_FEEDBACK"
    CHAT_QUERY = "CHAT_QUERY"


class TechStack(StrEnum):
    """Supported target technology stacks for AST parsing and Hybrid RAG filtering."""

    GOLANG = "golang"
    PHP = "php"
    LARAVEL = "laravel"
    JAVASCRIPT = "javascript"
    REACT = "react"
    TYPESCRIPT = "typescript"
    INERTIA = "inertia"
    TAILWIND = "tailwind"
    PYTHON = "python"
    DEVOPS = "devops"
    MONGODB = "mongodb"
    POSTGRESQL = "postgresql"
    MYSQL = "mysql"
    SQLITE = "sqlite"
    UNKNOWN = "unknown"

    @classmethod
    def from_extension(cls, extension: str) -> TechStack:
        """Maps a file extension (e.g. '.go', 'php', '.blade.php') to its primary TechStack."""
        normalized = extension.strip().lower().removeprefix(".")
        mapping: dict[str, TechStack] = {
            "go": cls.GOLANG,
            "php": cls.LARAVEL,
            "blade.php": cls.LARAVEL,
            "js": cls.JAVASCRIPT,
            "mjs": cls.JAVASCRIPT,
            "cjs": cls.JAVASCRIPT,
            "tsx": cls.REACT,
            "jsx": cls.REACT,
            "ts": cls.TYPESCRIPT,
            "mts": cls.TYPESCRIPT,
            "cts": cls.TYPESCRIPT,
            "py": cls.PYTHON,
            "pyi": cls.PYTHON,
            "sh": cls.DEVOPS,
            "bash": cls.DEVOPS,
            "dockerfile": cls.DEVOPS,
            "sql": cls.POSTGRESQL,
            "sqlite": cls.SQLITE,
            "sqlite3": cls.SQLITE,
        }
        return mapping.get(normalized, cls.UNKNOWN)
