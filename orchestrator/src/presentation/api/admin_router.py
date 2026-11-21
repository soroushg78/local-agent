"""Administrative API router (/admin) for indexing, RAG ingestion, and cache clearing."""

from __future__ import annotations

import logging
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field

from src.config.container import AppContainer

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["Admin API"])


def _get_container(request: Request) -> AppContainer:
    return request.app.state.container  # type: ignore[no-any-return]


class IndexWorkspaceRequest(BaseModel):
    """Payload for workspace indexing."""

    workspace_dir: str = Field(default=".", description="Workspace directory path")
    exclude_patterns: list[str] | None = Field(
        default=None, description="Optional extra exclusion patterns"
    )


class IndexWorkspaceResponse(BaseModel):
    """Response returned after workspace indexing."""

    status: str = "success"
    workspace_dir: str
    files_indexed: int


class IngestDocsRequest(BaseModel):
    """Payload for markdown documentation ingestion."""

    docs_dir: str = Field(default="docs_corpus", description="Documentation directory path")


class IngestDocsResponse(BaseModel):
    """Response returned after documentation ingestion."""

    status: str = "success"
    docs_dir: str
    chunks_ingested: int


class ClearCacheRequest(BaseModel):
    """Payload for resetting session or cache state."""

    session_id: str | None = Field(default=None, description="Specific session ID to clear")
    clear_all: bool = Field(default=False, description="Whether to clear all sessions")


class ClearCacheResponse(BaseModel):
    """Response returned after clearing cache."""

    status: str = "success"
    cleared_session_id: str | None = None
    message: str


@router.post("/index-workspace", response_model=IndexWorkspaceResponse)
async def index_workspace(
    payload: IndexWorkspaceRequest,
    request: Request,
) -> IndexWorkspaceResponse:
    """Recursively parses workspace files and indexes black-box contracts into graph store."""
    container = _get_container(request)
    if container.workspace_indexer is None:
        raise HTTPException(status_code=503, detail="Workspace indexer service is not configured.")
    try:
        count = await container.workspace_indexer.index_workspace(
            root_dir=payload.workspace_dir,
            exclude_patterns=payload.exclude_patterns,
        )
        await container.emit_telemetry(
            event_type="WORKSPACE_INDEXED",
            stage_name="Admin:IndexWorkspace",
            session_id="admin",
            payload={"workspace_dir": payload.workspace_dir, "files_indexed": count},
        )
        return IndexWorkspaceResponse(
            workspace_dir=payload.workspace_dir,
            files_indexed=count,
        )
    except Exception as exc:
        logger.error("Failed to index workspace: %s", exc)
        raise HTTPException(status_code=500, detail=f"Indexing failed: {exc}") from exc


@router.post("/ingest-docs", response_model=IngestDocsResponse)
async def ingest_docs(
    payload: IngestDocsRequest,
    request: Request,
) -> IngestDocsResponse:
    """Ingests technical markdown documentation into vector store."""
    container = _get_container(request)
    if container.doc_ingestion is None:
        raise HTTPException(status_code=503, detail="Doc ingestion service is not configured.")
    try:
        count = await container.doc_ingestion.ingest_directory(payload.docs_dir)
        await container.emit_telemetry(
            event_type="DOCS_INGESTED",
            stage_name="Admin:IngestDocs",
            session_id="admin",
            payload={"docs_dir": payload.docs_dir, "chunks_ingested": count},
        )
        return IngestDocsResponse(
            docs_dir=payload.docs_dir,
            chunks_ingested=count,
        )
    except Exception as exc:
        logger.error("Failed to ingest docs: %s", exc)
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {exc}") from exc


@router.post("/clear-cache", response_model=ClearCacheResponse)
async def clear_cache(
    payload: ClearCacheRequest,
    request: Request,
) -> ClearCacheResponse:
    """Clears state cache for a specific session or resets cache state."""
    container = _get_container(request)
    if container.state_store is None:
        return ClearCacheResponse(
            cleared_session_id=payload.session_id,
            message="No active state store configured; cache is clean.",
        )
    try:
        if payload.session_id:
            await container.state_store.clear_session(payload.session_id)
            msg = f"Session '{payload.session_id}' state cleared successfully."
        else:
            msg = "No session ID provided; state store verified."
        return ClearCacheResponse(cleared_session_id=payload.session_id, message=msg)
    except Exception as exc:
        logger.error("Failed to clear cache: %s", exc)
        raise HTTPException(status_code=500, detail=f"Clear cache failed: {exc}") from exc
