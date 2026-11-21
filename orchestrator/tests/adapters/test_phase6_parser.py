"""Unit tests for TreeSitterAdapter AST parser (Go, PHP, TypeScript, TSX)."""

from __future__ import annotations

import pytest

from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
from src.domain.entities.code_contract import HIDDEN_BODY_STUB
from src.domain.exceptions.domain_exceptions import ContractExtractionError


@pytest.fixture
def parser() -> TreeSitterAdapter:
    return TreeSitterAdapter()


def test_parser_supports_extensions(parser: TreeSitterAdapter) -> None:
    for ext in [".go", ".php", ".ts", ".tsx", ".js", ".jsx", ".mts", ".cts", "go", "ts"]:
        assert parser.supports_extension(ext) is True
    for ext in [".py", ".rs", ".md", ".json", "unknown", ""]:
        assert parser.supports_extension(ext) is False


def test_go_contract_extraction(parser: TreeSitterAdapter) -> None:
    code = (
        "// Package auth handles user authentication.\n"
        "package auth\n\n"
        'import (\n\t"context"\n\t"fmt"\n)\n\n'
        "// User represents an authenticated entity.\n"
        "type User struct {\n"
        "\tID   int\n"
        "\tName string\n"
        "}\n\n"
        "type Store[T any] struct {\n"
        "\tItems []T\n"
        "}\n\n"
        "type ReadWriter interface {\n"
        "\tReader\n"
        "\tWrite(p []byte) error\n"
        "}\n\n"
        "// Greet returns greeting string.\n"
        "func (u *User) Greet(msg string) string {\n"
        '\treturn fmt.Sprintf("%s: %s", u.Name, msg)\n'
        "}\n\n"
        "// NewUser creates a new user.\n"
        "func NewUser(name string) *User {\n"
        "\treturn &User{ID: 1, Name: name}\n"
        "}\n"
    )
    contract = parser.extract_contract("auth/user.go", code)
    assert contract.language == "go"
    assert "auth handles user authentication" in contract.file_docblock
    assert "context" in contract.imports and "fmt" in contract.imports
    assert any("Store[T any]" in t.name for t in contract.types)
    rw = next(t for t in contract.types if t.name == "ReadWriter")
    assert any("Reader" in f for f in rw.fields)
    assert any(t.name == "User" for t in contract.types)
    assert len(contract.functions) >= 2

    rendered = contract.render_black_box()
    assert HIDDEN_BODY_STUB in rendered
    assert "fmt.Sprintf" not in rendered
    assert "&User{ID: 1" not in rendered


def test_php_contract_extraction(parser: TreeSitterAdapter) -> None:
    code = (
        "<?php\n"
        "namespace App\\Services;\n\n"
        "use App\\Models\\User;\n"
        "use Illuminate\\Support\\Collection;\n\n"
        "/** Service for user management */\n"
        "class UserService {\n"
        "    public const ROLE_ADMIN = 'admin';\n"
        "    public function getUser(int $id): ?User {\n"
        "        return User::find($id);\n"
        "    }\n"
        "    private function hashPassword(string $p): string {\n"
        "        return md5($p);\n"
        "    }\n"
        "}\n\n"
        "function formatName(string $name): string {\n"
        "    return trim($name);\n"
        "}\n"
    )
    contract = parser.extract_contract("app/Services/UserService.php", code)
    assert contract.language == "php"
    assert "App\\Models\\User" in contract.imports
    assert len(contract.types) == 1
    user_service = contract.types[0]
    assert user_service.name == "UserService"
    assert any(m.name == "getUser" for m in user_service.methods)
    assert not any(m.name == "hashPassword" for m in user_service.methods)
    assert any(f.name == "formatName" for f in contract.functions)

    rendered = contract.render_black_box()
    assert HIDDEN_BODY_STUB in rendered
    assert "User::find" not in rendered
    assert "md5(" not in rendered


def test_ts_and_tsx_contract_extraction(parser: TreeSitterAdapter) -> None:
    ts_code = (
        "import { Config } from './config';\n"
        "export enum Color {\n"
        "    Red = 1,\n"
        "    Blue = 2,\n"
        "}\n\n"
        "export interface UserProfile {\n"
        "    id: number;\n"
        "    email: string;\n"
        "}\n\n"
        "export class ApiClient {\n"
        "    private token: string = '';\n"
        "    public async fetchData(url: string): Promise<UserProfile> {\n"
        "        return fetch(url).then(r => r.json());\n"
        "    }\n"
        "}\n"
    )
    ts_contract = parser.extract_contract("src/client.ts", ts_code)
    assert ts_contract.language == "typescript"
    assert "./config" in ts_contract.imports
    assert any(t.name == "Color" and t.kind == "enum" for t in ts_contract.types)
    assert any(t.name == "UserProfile" for t in ts_contract.types)
    client_cls = next(t for t in ts_contract.types if t.name == "ApiClient")
    assert any(m.name == "fetchData" for m in client_cls.methods)

    tsx_code = (
        "import React from 'react';\n"
        "export const App = () => {\n"
        "    return <button className=\"btn\">Click me</button>;\n"
        "};\n"
    )
    tsx_contract = parser.extract_contract("src/components/App.tsx", tsx_code)
    assert tsx_contract.language == "tsx"
    assert "react" in tsx_contract.imports
    assert any(f.name == "App" for f in tsx_contract.functions)


def test_syntax_validation(parser: TreeSitterAdapter) -> None:
    valid_go = "package main\nfunc main() {}\n"
    assert parser.validate_syntax("go", valid_go).is_valid is True

    valid_ts = "const x: number = 42;\n"
    assert parser.validate_syntax("ts", valid_ts).is_valid is True

    broken_go = "package main\nfunc Broken( {\n"
    res = parser.validate_syntax("go", broken_go)
    assert res.is_valid is False
    assert res.line is not None and res.line >= 1
    assert res.column is not None and res.column >= 1

    broken_ts = "const x = ;"
    assert parser.validate_syntax("typescript", broken_ts).is_valid is False

    unsupported = parser.validate_syntax("rust", "fn main() {}")
    assert unsupported.is_valid is False


def test_parser_edge_cases(parser: TreeSitterAdapter) -> None:
    empty_contract = parser.extract_contract("empty.go", "")
    assert empty_contract.file_path == "empty.go"
    assert len(empty_contract.types) == 0
    assert len(empty_contract.functions) == 0

    with pytest.raises(ContractExtractionError):
        parser.extract_contract("test.unsupported", "code")
