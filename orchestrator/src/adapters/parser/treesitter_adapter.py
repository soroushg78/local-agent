"""Tree-sitter AST parser adapter implementing ICodeParser port."""

from __future__ import annotations

import os
import tree_sitter
import tree_sitter_go
import tree_sitter_php
import tree_sitter_typescript

from src.adapters.parser.ast_utils import find_first_syntax_error
from src.adapters.parser.go_extractor import extract_go_contract, extract_go_imports
from src.adapters.parser.php_extractor import extract_php_contract, extract_php_imports
from src.adapters.parser.ts_extractor import extract_ts_contract, extract_ts_imports
from src.domain.entities.code_contract import FileContract
from src.domain.exceptions.domain_exceptions import ContractExtractionError
from src.ports.outbound.code_parser_port import ICodeParser, SyntaxCheckResult

SUPPORTED_EXTENSIONS: frozenset[str] = frozenset(
    {".go", ".php", ".ts", ".tsx", ".js", ".jsx", ".mts", ".cts"}
)


class TreeSitterAdapter(ICodeParser):
    """Adapts tree-sitter grammars (Go, PHP, TS, TSX) to ICodeParser."""

    def __init__(self) -> None:
        self._go_lang = tree_sitter.Language(tree_sitter_go.language())
        self._php_lang = tree_sitter.Language(tree_sitter_php.language_php_only())
        self._ts_lang = tree_sitter.Language(tree_sitter_typescript.language_typescript())
        self._tsx_lang = tree_sitter.Language(tree_sitter_typescript.language_tsx())

        self._parsers: dict[str, tree_sitter.Parser] = {
            "go": tree_sitter.Parser(self._go_lang),
            "php": tree_sitter.Parser(self._php_lang),
            "ts": tree_sitter.Parser(self._ts_lang),
            "tsx": tree_sitter.Parser(self._tsx_lang),
        }

    def _resolve_lang_key(self, ext_or_lang: str) -> str:
        key = ext_or_lang.lower().lstrip(".")
        if key in ("go", "golang"):
            return "go"
        if key == "php":
            return "php"
        if key in ("ts", "typescript", "js", "javascript", "mts", "cts"):
            return "ts"
        if key in ("tsx", "jsx"):
            return "tsx"
        return ""

    def supports_extension(self, extension: str) -> bool:
        ext = extension.lower() if extension.startswith(".") else f".{extension.lower()}"
        return ext in SUPPORTED_EXTENSIONS

    def validate_syntax(self, language: str, source_code: str) -> SyntaxCheckResult:
        lang_key = self._resolve_lang_key(language)
        if not lang_key:
            return SyntaxCheckResult(is_valid=False, error_message=f"Unsupported language: {language}")
        parser = self._parsers[lang_key]
        tree = parser.parse(source_code.encode("utf-8"))
        if not tree.root_node.has_error:
            return SyntaxCheckResult(is_valid=True)
        err = find_first_syntax_error(tree.root_node)
        if err:
            line, col, err_type = err
            return SyntaxCheckResult(
                is_valid=False,
                error_message=f"Syntax error: {err_type}",
                line=line,
                column=col,
            )
        return SyntaxCheckResult(
            is_valid=False,
            error_message="Syntax error detected in source code",
            line=1,
            column=1,
        )

    def extract_imports(self, file_path: str, source_code: str) -> list[str]:
        _, ext = os.path.splitext(file_path)
        lang_key = self._resolve_lang_key(ext)
        if not lang_key:
            return []
        parser = self._parsers[lang_key]
        code = source_code.encode("utf-8")
        tree = parser.parse(code)
        if lang_key == "go":
            return extract_go_imports(tree, code)
        if lang_key == "php":
            return extract_php_imports(tree, code)
        return extract_ts_imports(tree, code)

    def extract_contract(self, file_path: str, source_code: str) -> FileContract:
        _, ext = os.path.splitext(file_path)
        lang_key = self._resolve_lang_key(ext)
        if not lang_key:
            raise ContractExtractionError(file_path, f"Unsupported file extension: {ext}")
        parser = self._parsers[lang_key]
        tree = parser.parse(source_code.encode("utf-8"))
        if lang_key == "go":
            return extract_go_contract(file_path, source_code, tree)
        if lang_key == "php":
            return extract_php_contract(file_path, source_code, tree)
        return extract_ts_contract(file_path, source_code, tree, is_tsx=(lang_key == "tsx"))
