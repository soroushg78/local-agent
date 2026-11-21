"""Test helpers and test container factory for Phase 12 integration tests."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import Any

from src.adapters.embedding.infinity_adapter import InfinityAdapter
from src.adapters.graph_and_state.falkordb_graph_adapter import FalkorDBGraphAdapter
from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
from src.adapters.llm.llm_prompt_transpiler import LlmPromptTranspilerAdapter
from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
from src.adapters.vector.qdrant_adapter import QdrantAdapter
from src.application.services.doc_ingestion_service import DocIngestionService
from src.application.services.workspace_indexer_service import WorkspaceIndexerService
from src.application.stream.ast_stream_guard import HybridAstStreamGuard
from src.application.stream.micro_repair_service import MicroRepairService
from src.config.container import AppContainer
from src.config.pipeline_factory import create_default_pipeline
from src.config.settings import AppSettings
from src.domain.entities.chat_message import ChatMessage
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.ports.outbound.tokenizer_port import ITokenizer


class DummyE2ELLM(ILLMProvider, ITokenizer):
    """Stub LLM and Tokenizer for offline integration tests."""

    async def complete(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> str:
        return "```go\npackage main\n\nfunc main() {}\n```"

    async def stream_chat(
        self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None
    ) -> AsyncIterator[str]:
        for token in ["```go\n", "package main\n\n", "func main() {}\n", "```"]:
            yield token

    async def complete_structured(
        self, messages: Sequence[ChatMessage], json_schema: dict[str, Any], config: LLMGenerationConfig | None = None
    ) -> dict[str, Any]:
        return {}

    async def count_tokens(self, text: str) -> int:
        return max(1, len(text.split()))

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        return sum(len(m.content.split()) for m in messages) + len(messages) * 3


def create_test_container(dummy: DummyE2ELLM) -> AppContainer:
    """Builds a test AppContainer with in-memory adapters and 9-stage pipeline wired."""
    cfg = AppSettings()
    budget = TokenBudget.default_8k()
    graph = FalkorDBGraphAdapter(in_memory=True)
    state = RedisStateAdapter(in_memory=True)
    vector = QdrantAdapter(in_memory=True)
    infinity = InfinityAdapter(in_memory=True)
    parser = TreeSitterAdapter()
    chunker = MarkdownChunker()
    transpiler = LlmPromptTranspilerAdapter(dummy)
    indexer = WorkspaceIndexerService(parser=parser, graph_store=graph)
    doc_svc = DocIngestionService(chunker=chunker, embedding_provider=infinity, vector_store=vector)
    repair = MicroRepairService(llm_provider=dummy, code_parser=parser)
    guard = HybridAstStreamGuard(code_parser=parser, repair_service=repair)
    stages = create_default_pipeline(
        transpiler=transpiler,
        state_store=state,
        graph_store=graph,
        vector_store=vector,
        embedding_provider=infinity,
        reranker_provider=infinity,
        tokenizer=dummy,
    )
    return AppContainer(
        settings=cfg,
        token_budget=budget,
        llm_provider=dummy,
        tokenizer=dummy,
        prompt_transpiler=transpiler,
        graph_store=graph,
        state_store=state,
        vector_store=vector,
        embedding_provider=infinity,
        reranker_provider=infinity,
        code_parser=parser,
        workspace_indexer=indexer,
        doc_ingestion=doc_svc,
        micro_repair=repair,
        stream_guard=guard,
        pipeline_stages=stages,
    )
