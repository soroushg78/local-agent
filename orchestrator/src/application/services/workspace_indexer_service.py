"""Workspace Indexer Service for Black-Box Contract extraction and Graph ingestion."""

from __future__ import annotations

import fnmatch
import logging
import os
from collections.abc import Sequence
from pathlib import Path

from src.ports.outbound.code_parser_port import ICodeParser
from src.ports.outbound.graph_store_port import IGraphStore

logger = logging.getLogger(__name__)

DEFAULT_EXCLUDES: tuple[str, ...] = (
    ".git",
    "node_modules",
    "vendor",
    ".venv",
    "venv",
    "__pycache__",
    ".agents",
    "build",
    "dist",
    ".idea",
    ".vscode",
    ".pytest_cache",
    ".mypy_cache",
)

SUPPORTED_EXTENSIONS: tuple[str, ...] = (
    ".go",
    ".php",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
)


def resolve_dependency_path(
    source_file: Path,
    raw_import: str,
    root_dir: Path,
    supported_extensions: set[str],
) -> str:
    """Resolves relative imports into workspace-relative file paths when matched on disk."""
    clean_import = raw_import.strip("'\"")
    if clean_import.startswith("."):
        candidate = (source_file.parent / clean_import).resolve()
        if candidate.is_file():
            try:
                return candidate.relative_to(root_dir).as_posix()
            except ValueError:
                return clean_import
        for ext in supported_extensions:
            cand_ext = candidate.with_suffix(ext)
            if cand_ext.is_file():
                try:
                    return cand_ext.relative_to(root_dir).as_posix()
                except ValueError:
                    return clean_import
            cand_idx = candidate / f"index{ext}"
            if cand_idx.is_file():
                try:
                    return cand_idx.relative_to(root_dir).as_posix()
                except ValueError:
                    return clean_import
    return clean_import


class WorkspaceIndexerService:
    """Scans workspace directories, extracts AST contracts, and populates IGraphStore."""

    def __init__(
        self,
        parser: ICodeParser,
        graph_store: IGraphStore,
        default_excludes: Sequence[str] | None = None,
    ) -> None:
        self._parser = parser
        self._graph_store = graph_store
        self._default_excludes = (
            tuple(default_excludes) if default_excludes is not None else DEFAULT_EXCLUDES
        )

    async def index_workspace(
        self,
        root_dir: str | Path,
        exclude_patterns: Sequence[str] | None = None,
    ) -> int:
        """Recursively parses supported files in root_dir and upserts contracts into graph store."""
        root_path = Path(root_dir).resolve()
        if not root_path.is_dir():
            logger.warning("Workspace root directory does not exist: %s", root_path)
            return 0

        excludes = set(self._default_excludes)
        if exclude_patterns:
            excludes.update(exclude_patterns)

        supported_exts = {
            ext for ext in SUPPORTED_EXTENSIONS if self._parser.supports_extension(ext)
        }

        indexed_count = 0

        for current_root, dirs, files in os.walk(root_path):
            dirs[:] = [
                d
                for d in dirs
                if d not in excludes and not any(fnmatch.fnmatch(d, pat) for pat in excludes)
            ]

            curr_path = Path(current_root)
            for file_name in files:
                if any(fnmatch.fnmatch(file_name, pat) for pat in excludes):
                    continue

                file_path = curr_path / file_name
                ext = file_path.suffix.lower()
                if not self._parser.supports_extension(ext):
                    continue

                try:
                    rel_path = file_path.relative_to(root_path).as_posix()
                except ValueError:
                    rel_path = file_path.as_posix()

                try:
                    source_code = file_path.read_text(encoding="utf-8", errors="replace")
                except Exception as exc:
                    logger.warning("Failed to read %s: %s", file_path, exc)
                    continue

                try:
                    contract = self._parser.extract_contract(rel_path, source_code)
                    raw_imports = self._parser.extract_imports(rel_path, source_code)
                    resolved_deps = [
                        resolve_dependency_path(file_path, imp, root_path, supported_exts)
                        for imp in raw_imports
                    ]
                    await self._graph_store.upsert_contract(contract, resolved_deps)
                    indexed_count += 1
                except Exception as exc:
                    logger.error("Failed to index contract for %s: %s", rel_path, exc)

        return indexed_count
