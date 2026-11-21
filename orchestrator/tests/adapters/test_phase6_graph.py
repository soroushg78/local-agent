"""Unit tests for FalkorDBGraphAdapter, InMemoryGraphStore, and WorkspaceIndexerService."""

from __future__ import annotations

from pathlib import Path
import pytest

from src.adapters.graph_and_state.falkordb_graph_adapter import FalkorDBGraphAdapter
from src.adapters.graph_and_state.in_memory_graph_store import InMemoryGraphStore
from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
from src.application.services.workspace_indexer_service import WorkspaceIndexerService
from src.domain.entities.code_contract import (
    FileContract,
    MethodSignature,
    TypeDefinition,
)


def _make_sample_contract(path: str, lang: str = "go") -> FileContract:
    return FileContract(
        file_path=path,
        language=lang,
        content_hash="dummy_hash_123",
        file_docblock=f"Docblock for {path}",
        imports=("dep1.go",),
        types=(
            TypeDefinition(
                kind="struct",
                name="Item",
                fields=("ID int",),
                methods=(MethodSignature(name="GetID", signature="func (i *Item) GetID() int"),),
            ),
        ),
        functions=(MethodSignature(name="NewItem", signature="func NewItem() *Item"),),
    )


@pytest.mark.asyncio
async def test_graph_adapter_upsert_and_get() -> None:
    store = FalkorDBGraphAdapter(in_memory=True)
    c = _make_sample_contract("models/item.go")
    await store.upsert_contract(c, ["utils/math.go"])

    fetched = await store.get_contract("models/item.go")
    assert fetched is not None
    assert fetched.file_path == c.file_path
    assert fetched.language == c.language
    assert len(fetched.types) == 1
    assert fetched.types[0].methods[0].name == "GetID"

    missing = await store.get_contract("missing.go")
    assert missing is None


@pytest.mark.asyncio
async def test_graph_adapter_1_hop_dependencies() -> None:
    store = InMemoryGraphStore()
    dep_a = _make_sample_contract("pkg/a.go")
    dep_b = _make_sample_contract("pkg/b.go")
    main_c = _make_sample_contract("cmd/main.go")

    await store.upsert_contract(dep_a, [])
    await store.upsert_contract(dep_b, [])
    await store.upsert_contract(main_c, ["pkg/a.go", "pkg/b.go", "pkg/missing.go"])

    deps = await store.get_one_hop_dependencies("cmd/main.go")
    dep_paths = {d.file_path for d in deps}
    assert dep_paths == {"pkg/a.go", "pkg/b.go"}


@pytest.mark.asyncio
async def test_graph_adapter_delete_file() -> None:
    store = FalkorDBGraphAdapter(in_memory=True)
    c = _make_sample_contract("temp.go")
    await store.upsert_contract(c, [])
    assert await store.get_contract("temp.go") is not None

    await store.delete_file("temp.go")
    assert await store.get_contract("temp.go") is None


@pytest.mark.asyncio
async def test_graph_adapter_offline_fallback() -> None:
    adapter = FalkorDBGraphAdapter(port=65530, socket_timeout=0.2, auto_fallback=True)
    assert adapter.is_in_memory is True
    c = _make_sample_contract("fallback.go")
    await adapter.upsert_contract(c, [])
    res = await adapter.get_contract("fallback.go")
    assert res is not None and res.file_path == "fallback.go"


@pytest.mark.asyncio
async def test_workspace_indexer_indexing(tmp_path: Path) -> None:
    parser = TreeSitterAdapter()
    graph = InMemoryGraphStore()
    indexer = WorkspaceIndexerService(parser, graph)

    (tmp_path / "dep.go").write_text("package main\ntype Dep struct {}\n", encoding="utf-8")
    (tmp_path / "main.go").write_text(
        'package main\nimport "./dep"\nfunc Run() {}\n',
        encoding="utf-8",
    )
    (tmp_path / "service.php").write_text(
        "<?php\nclass Svc {\n    public function execute(): void {}\n}\n",
        encoding="utf-8",
    )
    (tmp_path / "client.ts").write_text(
        "export class Client {\n    public call(): void {}\n}\n",
        encoding="utf-8",
    )

    indexed = await indexer.index_workspace(tmp_path)
    assert indexed == 4

    contract_main = await graph.get_contract("main.go")
    assert contract_main is not None
    deps = await graph.get_one_hop_dependencies("main.go")
    assert len(deps) == 1
    assert deps[0].file_path == "dep.go"


@pytest.mark.asyncio
async def test_workspace_indexer_exclusions(tmp_path: Path) -> None:
    parser = TreeSitterAdapter()
    graph = InMemoryGraphStore()
    indexer = WorkspaceIndexerService(parser, graph)

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "index.ts").write_text("export const val = 1;\n", encoding="utf-8")

    for excluded in [".git", "node_modules", "vendor", ".venv"]:
        ex_dir = tmp_path / excluded
        ex_dir.mkdir()
        (ex_dir / "ignored.ts").write_text("export const bad = 0;\n", encoding="utf-8")

    indexed = await indexer.index_workspace(tmp_path)
    assert indexed == 1
    assert await graph.get_contract("src/index.ts") is not None
    assert await graph.get_contract("node_modules/ignored.ts") is None


@pytest.mark.asyncio
async def test_workspace_indexer_error_resilience(tmp_path: Path) -> None:
    parser = TreeSitterAdapter()
    graph = InMemoryGraphStore()
    indexer = WorkspaceIndexerService(parser, graph)

    count = await indexer.index_workspace(tmp_path / "non_existent_folder")
    assert count == 0
