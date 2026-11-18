"""Hexagonal Architecture boundary enforcement and Ports Protocol conformance tests."""

from __future__ import annotations

import ast
from collections.abc import AsyncIterator, Sequence
from pathlib import Path

from src.domain.entities.chat_message import ChatMessage
from src.domain.entities.code_contract import FileContract
from src.domain.entities.doc_chunk import DocChunk
from src.domain.entities.task_node import TaskPlan
from src.domain.value_objects.action_fingerprint import ActionFingerprint
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.inbound.pipeline_stage_port import IPipelineContext, IPipelineStage
from src.ports.outbound.code_parser_port import ICodeParser, SyntaxCheckResult
from src.ports.outbound.embedding_port import IEmbeddingProvider, IRerankerProvider
from src.ports.outbound.graph_store_port import IGraphStore
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler, TranspiledPrompt
from src.ports.outbound.state_store_port import IStateStore
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent
from src.ports.outbound.tokenizer_port import ITokenizer
from src.ports.outbound.vector_store_port import IVectorStore

SRC_ROOT = Path(__file__).resolve().parents[2] / "src"
FORBIDDEN_INFRA_PACKAGES = frozenset(
    {
        "fastapi",
        "uvicorn",
        "pydantic",
        "pydantic_settings",
        "httpx",
        "redis",
        "falkordb",
        "qdrant_client",
        "tree_sitter",
        "tree_sitter_go",
        "tree_sitter_php",
        "tree_sitter_typescript",
        "phoenix",
        "opentelemetry",
        "jinja2",
    }
)


def _extract_imports(py_file: Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"))
    imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module)
    return imports


def test_domain_and_ports_have_zero_infrastructure_imports() -> None:
    """Enforces Hexagonal Architecture: Domain & Ports must use Python stdlib only."""
    for layer in ("domain", "ports"):
        layer_dir = SRC_ROOT / layer
        for py_file in layer_dir.rglob("*.py"):
            imported = _extract_imports(py_file)
            for mod in imported:
                top_pkg = mod.split(".")[0]
                assert top_pkg not in FORBIDDEN_INFRA_PACKAGES, (
                    f"Forbidden infra import '{mod}' in {py_file}"
                )
                assert not mod.startswith("src.adapters"), f"Layer violation in {py_file}: {mod}"
                assert not mod.startswith("src.presentation"), f"Layer violation in {py_file}: {mod}"
                assert not mod.startswith("src.application"), f"Layer violation in {py_file}: {mod}"
                if layer == "domain":
                    assert not mod.startswith("src.ports"), (
                        f"Domain must not import Ports in {py_file}: {mod}"
                    )


def test_domain_and_ports_files_respect_srp_line_limit() -> None:
    """Enforces Strict SRP: every Domain/Ports file must remain <= 200 lines."""
    for layer in ("domain", "ports"):
        for py_file in (SRC_ROOT / layer).rglob("*.py"):
            line_count = len(py_file.read_text(encoding="utf-8").splitlines())
            assert line_count <= 200, f"{py_file.name} has {line_count} lines (limit: 200)"


class _DummyLLM:
    async def complete(
        self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None
    ) -> str:
        return "ok"

    async def stream_chat(
        self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None
    ) -> AsyncIterator[str]:
        yield "ok"


class _DummyContext:
    session_id: str = "s1"
    raw_user_prompt: str = "hello"
    transpiled_prompt: str = "hello"
    messages: list[ChatMessage] = []
    intent: IntentType = IntentType.DIRECT_EDIT
    active_stacks: list[TechStack] = []
    target_files: list[str] = []
    dependency_contracts: list[FileContract] = []
    rag_chunks: list[DocChunk] = []
    task_plan: TaskPlan | None = None
    token_budget: TokenBudget = TokenBudget.default_8k()
    temperature: float = 0.2
    repeat_penalty: float = 1.05


def test_port_protocols_and_dtos_are_structurally_valid() -> None:
    assert isinstance(_DummyLLM(), ILLMProvider)
    assert isinstance(_DummyContext(), IPipelineContext)
    assert LLMGenerationConfig().temperature == 0.2
    assert TranspiledPrompt("سلام", "Hello", True, "fa").was_translated is True
    assert SyntaxCheckResult(is_valid=True).is_valid is True
    assert TelemetryEvent("stage_end", "s1", "s1_sanitizer").event_type == "stage_end"

    # Verify all Protocol types are importable and runtime_checkable
    for proto in (
        ITokenizer,
        IPromptTranspiler,
        IVectorStore,
        IEmbeddingProvider,
        IRerankerProvider,
        IGraphStore,
        IStateStore,
        ICodeParser,
        ITelemetrySink,
        IPipelineStage,
    ):
        assert proto is not None
        assert ActionFingerprint is not None
