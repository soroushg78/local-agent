"""Hexagonal Dependency Injection Container wiring Ports to concrete Adapters."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.adapters.embedding.infinity_adapter import InfinityAdapter
from src.adapters.graph_and_state.falkordb_graph_adapter import FalkorDBGraphAdapter
from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
from src.adapters.llm.llama_cpp_adapter import LlamaCppAdapter
from src.adapters.llm.llm_prompt_transpiler import LlmPromptTranspilerAdapter
from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
from src.adapters.telemetry.phoenix_otel_adapter import PhoenixOtelAdapter
from src.adapters.telemetry.prompt_trace_logger import PromptTraceLogger
from src.adapters.telemetry.websocket_hud_broadcaster import WebsocketHudBroadcaster
from src.adapters.vector.qdrant_adapter import QdrantAdapter
from src.application.services.doc_ingestion_service import DocIngestionService
from src.application.services.workspace_indexer_service import WorkspaceIndexerService
from src.application.stream.ast_stream_guard import HybridAstStreamGuard
from src.application.stream.micro_repair_service import MicroRepairService
from src.config.pipeline_factory import create_default_pipeline
from src.config.settings import AppSettings
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.inbound.pipeline_stage_port import IPipelineStage
from src.ports.outbound.code_parser_port import ICodeParser
from src.ports.outbound.embedding_port import IEmbeddingProvider, IRerankerProvider
from src.ports.outbound.graph_store_port import IGraphStore
from src.ports.outbound.llm_provider_port import ILLMProvider
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler
from src.ports.outbound.state_store_port import IStateStore
from src.ports.outbound.telemetry_port import IHudBroadcaster, ITelemetrySink
from src.ports.outbound.tokenizer_port import ITokenizer
from src.ports.outbound.vector_store_port import IVectorStore

_GLOBAL_CONTAINER: AppContainer | None = None


def get_container() -> AppContainer:
    """Returns the singleton container instance, creating one if not yet initialized."""
    global _GLOBAL_CONTAINER
    if _GLOBAL_CONTAINER is None:
        _GLOBAL_CONTAINER = AppContainer.build()
    return _GLOBAL_CONTAINER


def set_container(container: AppContainer | None) -> None:
    """Explicitly sets or resets the global container instance."""
    global _GLOBAL_CONTAINER
    _GLOBAL_CONTAINER = container


@dataclass(slots=True)
class AppContainer:
    """Central DI registry holding configured Ports and infrastructure lifecycle hooks."""

    settings: AppSettings
    token_budget: TokenBudget
    llm_provider: ILLMProvider
    tokenizer: ITokenizer
    prompt_transpiler: IPromptTranspiler
    hud_broadcaster: IHudBroadcaster = field(default_factory=WebsocketHudBroadcaster)
    phoenix_sink: ITelemetrySink = field(
        default_factory=lambda: PhoenixOtelAdapter(enabled=False)
    )
    prompt_trace_logger: PromptTraceLogger = field(default_factory=PromptTraceLogger)
    _llama_adapter: LlamaCppAdapter | None = None
    graph_store: IGraphStore | None = None
    state_store: IStateStore | None = None
    vector_store: IVectorStore | None = None
    embedding_provider: IEmbeddingProvider | None = None
    reranker_provider: IRerankerProvider | None = None
    code_parser: ICodeParser | None = None
    workspace_indexer: WorkspaceIndexerService | None = None
    doc_ingestion: DocIngestionService | None = None
    micro_repair: MicroRepairService | None = None
    stream_guard: HybridAstStreamGuard | None = None
    pipeline_stages: list[IPipelineStage] = field(default_factory=list)

    @classmethod
    def build(cls, settings: AppSettings | None = None) -> AppContainer:
        """Instantiates and wires all Ports and Adapters from AppSettings."""
        cfg = settings or AppSettings()
        budget = TokenBudget.for_context_window(cfg.llama_context_size)
        llama = LlamaCppAdapter(
            base_url=cfg.llama_server_url,
            model_name=cfg.llama_model_filename,
            timeout_seconds=cfg.llama_timeout_seconds,
        )
        transpiler = LlmPromptTranspilerAdapter(
            llm_provider=llama,
            max_tokens=cfg.transpiler_max_tokens,
        )
        broadcaster = WebsocketHudBroadcaster(token_budget=budget)
        phoenix = PhoenixOtelAdapter(
            endpoint=cfg.otel_exporter_otlp_endpoint,
            service_name="symphonic-orchestrator",
        )
        parser = TreeSitterAdapter()
        graph = FalkorDBGraphAdapter(
            host=cfg.falkordb_host, port=cfg.falkordb_port, auto_fallback=True
        )
        state = RedisStateAdapter(redis_url=cfg.redis_url)
        vector = QdrantAdapter(host=cfg.qdrant_host, port=cfg.qdrant_port)
        infinity = InfinityAdapter(base_url=cfg.infinity_url)
        chunker = MarkdownChunker()
        indexer = WorkspaceIndexerService(parser=parser, graph_store=graph)
        doc_svc = DocIngestionService(
            chunker=chunker,
            embedding_provider=infinity,
            vector_store=vector,
        )
        repair = MicroRepairService(
            llm_provider=llama,
            code_parser=parser,
            telemetry_sink=broadcaster,
        )
        guard = HybridAstStreamGuard(
            code_parser=parser,
            repair_service=repair,
            telemetry_sink=broadcaster,
        )
        stages = create_default_pipeline(
            transpiler=transpiler,
            state_store=state,
            graph_store=graph,
            vector_store=vector,
            embedding_provider=infinity,
            reranker_provider=infinity,
            tokenizer=llama,
            telemetry_sink=broadcaster,
        )
        return cls(
            settings=cfg,
            token_budget=budget,
            llm_provider=llama,
            tokenizer=llama,
            prompt_transpiler=transpiler,
            hud_broadcaster=broadcaster,
            phoenix_sink=phoenix,
            prompt_trace_logger=PromptTraceLogger(log_dir=cfg.prompt_logs_dir),
            _llama_adapter=llama,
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

    async def emit_telemetry(
        self,
        event_type: str,
        stage_name: str,
        session_id: str,
        payload: dict[str, object],
    ) -> None:
        """Convenience dispatcher to emit a TelemetryEvent across all active sinks."""
        from src.ports.outbound.telemetry_port import TelemetryEvent

        event = TelemetryEvent(
            event_type=event_type,
            stage_name=stage_name,
            session_id=session_id,
            payload=payload,
        )
        await self.hud_broadcaster.emit(event)
        await self.phoenix_sink.emit(event)

    async def shutdown(self) -> None:
        """Gracefully flushes telemetry sinks and closes underlying network clients."""
        await self.phoenix_sink.flush()
        await self.hud_broadcaster.flush()
        if self._llama_adapter is not None:
            await self._llama_adapter.aclose()
