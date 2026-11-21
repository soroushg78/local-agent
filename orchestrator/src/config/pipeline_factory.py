"""Pipeline factory building the complete 9-stage Symphonic agentic pipeline."""

from __future__ import annotations

from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
from src.application.stages.s2_prompt_transpiler import BilingualPromptTranspilerStage
from src.application.stages.s3_intent_router import SemanticIntentRouterStage
from src.application.stages.s4_dag_planner import DagTaskPlannerStage
from src.application.stages.s5_contract_harvester import BlackBoxContractHarvesterStage
from src.application.stages.s6_read_interceptor import DependencyReadInterceptorStage
from src.application.stages.s7_hybrid_rag_retriever import HybridRagRetrievalStage
from src.application.stages.s8_circuit_breaker import CircuitBreakerGuardStage
from src.application.stages.s9_prompt_compiler import KvAlignedPromptCompiler
from src.ports.inbound.pipeline_stage_port import IPipelineStage
from src.ports.outbound.embedding_port import IEmbeddingProvider, IRerankerProvider
from src.ports.outbound.graph_store_port import IGraphStore
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler
from src.ports.outbound.state_store_port import IStateStore
from src.ports.outbound.telemetry_port import ITelemetrySink
from src.ports.outbound.tokenizer_port import ITokenizer
from src.ports.outbound.vector_store_port import IVectorStore


def create_default_pipeline(
    transpiler: IPromptTranspiler,
    state_store: IStateStore,
    graph_store: IGraphStore,
    vector_store: IVectorStore,
    embedding_provider: IEmbeddingProvider,
    reranker_provider: IRerankerProvider,
    tokenizer: ITokenizer,
    telemetry_sink: ITelemetrySink | None = None,
) -> list[IPipelineStage]:
    """Constructs and returns the canonical 9-stage Chain-of-Responsibility pipeline."""
    return [
        IdeHistorySanitizerStage(),
        BilingualPromptTranspilerStage(transpiler=transpiler),
        SemanticIntentRouterStage(),
        DagTaskPlannerStage(state_store=state_store, telemetry_sink=telemetry_sink),
        BlackBoxContractHarvesterStage(graph_store=graph_store, telemetry_sink=telemetry_sink),
        DependencyReadInterceptorStage(graph_store=graph_store, telemetry_sink=telemetry_sink),
        HybridRagRetrievalStage(
            vector_store=vector_store,
            embedding_provider=embedding_provider,
            reranker_provider=reranker_provider,
            telemetry_sink=telemetry_sink,
        ),
        CircuitBreakerGuardStage(state_store=state_store, telemetry_sink=telemetry_sink),
        KvAlignedPromptCompiler(tokenizer=tokenizer, telemetry_sink=telemetry_sink),
    ]
