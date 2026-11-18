"""Symphonic Agent Orchestrator - Main Application Bootstrapper & DI Wiring.

Phase 3: Full Hexagonal DI container wiring Presentation Layer to LlamaCppAdapter,
exact /tokenize Tokenizer, and Bilingual Persian-to-English Prompt Transpiler.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config.container import AppContainer
from src.config.settings import AppSettings
from src.presentation.api.v1_openai_router import router as openai_v1_router


def create_app(container: AppContainer | None = None) -> FastAPI:
    """Application factory supporting clean DI override in unit and integration tests."""
    settings = container.settings if container is not None else AppSettings()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        active_container = container or AppContainer.build(settings)
        application.state.container = active_container
        try:
            yield
        finally:
            if container is None:
                await active_container.shutdown()

    application = FastAPI(
        title="Symphonic Agent Orchestrator",
        description="Hexagonal Agentic Orchestration Layer for Autonomous Coding Agents",
        version="0.3.0",
        lifespan=lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(openai_v1_router)

    @application.get("/health", tags=["Health"])
    async def health_check() -> JSONResponse:
        """Infrastructure and orchestrator liveness endpoint."""
        return JSONResponse(
            content={
                "status": "healthy",
                "service": "orchestrator",
                "phase": "phase_3_llm_openai_gateway",
                "model": settings.served_model_name,
                "context_size": settings.llama_context_size,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )

    @application.get("/", tags=["Root"])
    async def root() -> JSONResponse:
        """Service root metadata endpoint."""
        return JSONResponse(
            content={
                "name": "Symphonic Agent Orchestrator",
                "version": "0.3.0",
                "status": "online",
                "docs_url": "/docs",
                "health_url": "/health",
                "openai_base_url": "/v1",
            }
        )

    return application


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
