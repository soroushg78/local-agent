"""Hexagonal Dependency Injection Container wiring Ports to concrete Adapters."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.adapters.llm.llama_cpp_adapter import LlamaCppAdapter
from src.adapters.llm.llm_prompt_transpiler import LlmPromptTranspilerAdapter
from src.adapters.telemetry.phoenix_otel_adapter import PhoenixOtelAdapter
from src.adapters.telemetry.websocket_hud_broadcaster import WebsocketHudBroadcaster
from src.config.settings import AppSettings
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.outbound.llm_provider_port import ILLMProvider
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler
from src.ports.outbound.telemetry_port import IHudBroadcaster, ITelemetrySink
from src.ports.outbound.tokenizer_port import ITokenizer

# WARNING: Singleton instance intended for single-worker deployment (-np 1 / uvicorn single-worker).
_GLOBAL_CONTAINER: AppContainer | None = None


def get_container() -> AppContainer:
    """Returns the singleton container instance, creating one if not yet initialized."""
    global _GLOBAL_CONTAINER
    if _GLOBAL_CONTAINER is None:
        _GLOBAL_CONTAINER = AppContainer.build()
    return _GLOBAL_CONTAINER


def set_container(container: AppContainer | None) -> None:
    """Explicitly sets or resets the global container instance (useful for tests/lifespan)."""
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
    _llama_adapter: LlamaCppAdapter | None = None

    @classmethod
    def build(cls, settings: AppSettings | None = None) -> AppContainer:
        """Instantiates and wires all Ports and Adapters from AppSettings."""
        cfg = settings or AppSettings()
        budget = TokenBudget.for_context_window(cfg.llama_context_size)
        llama_adapter = LlamaCppAdapter(
            base_url=cfg.llama_server_url,
            model_name=cfg.llama_model_filename,
            timeout_seconds=cfg.llama_timeout_seconds,
        )
        transpiler = LlmPromptTranspilerAdapter(
            llm_provider=llama_adapter,
            max_tokens=cfg.transpiler_max_tokens,
        )
        broadcaster = WebsocketHudBroadcaster(token_budget=budget)
        phoenix = PhoenixOtelAdapter(
            endpoint=cfg.otel_exporter_otlp_endpoint,
            service_name="symphonic-orchestrator",
        )
        return cls(
            settings=cfg,
            token_budget=budget,
            llm_provider=llama_adapter,
            tokenizer=llama_adapter,
            prompt_transpiler=transpiler,
            hud_broadcaster=broadcaster,
            phoenix_sink=phoenix,
            _llama_adapter=llama_adapter,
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
