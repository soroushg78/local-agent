# Python Testing (`pytest`), FastAPI `ASGITransport` & Tree-sitter

## Async `pytest` Testing with `httpx.ASGITransport`
Test FastAPI apps completely in-process without opening network ports by wrapping `app` with `httpx.ASGITransport` inside `async with app.router.lifespan_context(app):`. Use `@pytest.mark.parametrize` for compact matrix coverage.

```python
import httpx
import pytest
from fastapi import FastAPI


@pytest.mark.asyncio
@pytest.mark.parametrize("path,expected_status", [("/health", 200), ("/v1/models", 200)])
async def test_api_endpoints(app: FastAPI, path: str, expected_status: int) -> None:
    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            resp = await client.get(path)
            assert resp.status_code == expected_status
```

## Tree-sitter Multi-Language AST Parsing (`go`, `php`, `typescript`)
Tree-sitter v0.22+ instantiates `Parser(Language(language_module.language()))` cleanly in Python, allowing fast incremental syntax validation (`tree.root_node.has_error`) and signature extraction without executing untrusted code.

```python
import tree_sitter_go as tsgo
from tree_sitter import Language, Parser


def validate_go_syntax(source_code: str) -> tuple[bool, int | None]:
    parser = Parser(Language(tsgo.language()))
    tree = parser.parse(source_code.encode("utf-8"))
    if not tree.root_node.has_error:
        return True, None
    return False, tree.root_node.start_point[0] + 1
```

## Strict `pyproject.toml`, `mypy --strict` & Structured Logging
Centralize `pytest`, `mypy`, and `ruff` configuration inside `pyproject.toml`, type all function signatures strictly (no untyped `Any` leaks), and log structured key-value events via Python's `logging` module with explicit logger names (`logging.getLogger(__name__)`).
