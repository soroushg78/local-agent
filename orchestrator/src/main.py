"""
Symphonic Agent Orchestrator - Main Application Entrypoint.

Phase 1: Temporary health check endpoint and bootstrapper setup.
Full Hexagonal dependency injection will be wired in Phase 3.
"""

from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Symphonic Agent Orchestrator",
    description="Hexagonal Agentic Orchestration Layer for Autonomous Coding Agents",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:6006",
        "http://127.0.0.1:6006",
    ],
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check() -> JSONResponse:
    """Phase 1 infrastructure verification endpoint."""
    return JSONResponse(
        content={
            "status": "healthy",
            "service": "orchestrator",
            "phase": "phase_1_infrastructure",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    )


@app.get("/", tags=["Root"])
async def root() -> JSONResponse:
    """Service root endpoint."""
    return JSONResponse(
        content={
            "name": "Symphonic Agent Orchestrator",
            "version": "0.1.0",
            "status": "online",
            "docs_url": "/docs",
            "health_url": "/health",
        }
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
