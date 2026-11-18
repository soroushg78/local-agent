"""Hexagonal Dependency Injection Container wiring Ports to concrete Adapters."""

from __future__ import annotations

from dataclasses import dataclass

from src.adapters.llm.llama_cpp_adapter import LlamaCppAdapter
from src.adapters.llm.llm_prompt_transpiler import LlmPromptTranspilerAdapter
from src.config.settings import AppSettings
from src.domain.value_objects.token_budget import TokenBudget
from src.ports.outbound.llm_provider_port import ILLMProvider
from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler
from src.ports.outbound.tokenizer_port import ITokenizer


@dataclass(slots=True)
class AppContainer:
    """Central DI registry holding configured Ports and infrastructure lifecycle hooks."""

    settings: AppSettings
    token_budget: TokenBudget
    llm_provider: ILLMProvider
    tokenizer: ITokenizer
    prompt_transpiler: IPromptTranspiler
    _llama_adapter: LlamaCppAdapter | None = None

    @classmethod
    def build(cls, settings: AppSettings | None = None) -> AppContainer:
        """Instantiates and wires all Phase 3 Ports and Adapters from AppSettings."""
        cfg = settings or AppSettings()
        llama_adapter = LlamaCppAdapter(
            base_url=cfg.llama_server_url,
            model_name=cfg.llama_model_filename,
            timeout_seconds=cfg.llama_timeout_seconds,
        )
        transpiler = LlmPromptTranspilerAdapter(
            llm_provider=llama_adapter,
            max_tokens=cfg.transpiler_max_tokens,
        )
        return cls(
            settings=cfg,
            token_budget=TokenBudget.for_context_window(cfg.llama_context_size),
            llm_provider=llama_adapter,
            tokenizer=llama_adapter,
            prompt_transpiler=transpiler,
            _llama_adapter=llama_adapter,
        )

    async def shutdown(self) -> None:
        """Gracefully closes underlying HTTP clients and connections."""
        if self._llama_adapter is not None:
            await self._llama_adapter.aclose()
