"""Symphonic Agent Orchestrator - Main Application Bootstrapper & DI Wiring.

Phase 4: Hexagonal DI container wiring Presentation Layer to Cockpit Live HUD
dashboard (/hud, /hud/ws) and Arize Phoenix OpenTelemetry tracing.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config.container import AppContainer, set_container
from src.config.settings import AppSettings
from src.presentation.api.admin_router import router as admin_router
from src.presentation.api.v1_openai_router import router as openai_v1_router
from src.presentation.hud.hud_router import hud_router


def create_app(container: AppContainer | None = None) -> FastAPI:
    """Application factory supporting clean DI override in unit and integration tests."""
    settings = container.settings if container is not None else AppSettings()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        active_container = container or AppContainer.build(settings)
        application.state.container = active_container
        set_container(active_container)
        try:
            yield
        finally:
            set_container(None)
            if container is None:
                await active_container.shutdown()

    application = FastAPI(
        title="Symphonic Agent Orchestrator",
        description="Hexagonal Agentic Orchestration Layer for Autonomous Coding Agents",
        version="0.4.0",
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
    application.include_router(admin_router)
    application.include_router(hud_router)

    @application.get("/health", tags=["Health"])
    async def health_check() -> JSONResponse:
        """Infrastructure and orchestrator liveness endpoint."""
        return JSONResponse(
            content={
                "status": "healthy",
                "service": "orchestrator",
                "phase": "phase_12_e2e_integration",
                "model": settings.served_model_name,
                "context_size": settings.llama_context_size,
                "hud_url": "/hud",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )

    @application.get("/", tags=["Root"])
    async def root() -> JSONResponse:
        """Service root metadata endpoint."""
        return JSONResponse(
            content={
                "name": "Symphonic Agent Orchestrator",
                "version": "0.4.0",
                "status": "online",
                "docs_url": "/docs",
                "health_url": "/health",
                "hud_url": "/hud",
                "phoenix_ui": settings.phoenix_ui_url,
                "openai_base_url": "/v1",
            }
        )

    return application


app = create_app()

if __name__ == "__main__":
    import uvicorn  # type: ignore[import-not-found]

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
