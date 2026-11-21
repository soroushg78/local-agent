"""Integration tests for Phase 12 Admin API endpoints and IDE configurations."""

from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from src.main import create_app
from tests.presentation.phase12_helpers import DummyE2ELLM, create_test_container


@pytest.mark.asyncio
async def test_admin_router_endpoints(tmp_path: Path) -> None:
    """Verifies /admin/index-workspace, /admin/ingest-docs, and /admin/clear-cache."""
    sample_file = tmp_path / "main.go"
    sample_file.write_text("package main\n\nfunc Hello() string { return \"ok\" }", encoding="utf-8")

    dummy = DummyE2ELLM()
    container = create_test_container(dummy)
    app = create_app(container=container)

    async with app.router.lifespan_context(app):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            idx_resp = await client.post("/admin/index-workspace", json={"workspace_dir": str(tmp_path)})
            assert idx_resp.status_code == 200
            idx_data = idx_resp.json()
            assert idx_data["status"] == "success"
            assert idx_data["files_indexed"] >= 1

            ingest_resp = await client.post("/admin/ingest-docs", json={"docs_dir": "docs_corpus"})
            assert ingest_resp.status_code == 200
            ingest_data = ingest_resp.json()
            assert ingest_data["status"] == "success"
            assert ingest_data["chunks_ingested"] >= 1

            clr_resp = await client.post("/admin/clear-cache", json={"session_id": "test_e2e_sess"})
            assert clr_resp.status_code == 200
            clr_data = clr_resp.json()
            assert clr_data["status"] == "success"
            assert clr_data["cleared_session_id"] == "test_e2e_sess"


def test_ide_configuration_files() -> None:
    """Verifies syntax and required schema keys of Roo Code and Continue config files."""
    roo_path = Path("roo_code_settings.json")
    continue_path = Path("continue_config.json")

    assert roo_path.exists(), "roo_code_settings.json must exist in repository root."
    assert continue_path.exists(), "continue_config.json must exist in repository root."

    roo_data = json.loads(roo_path.read_text(encoding="utf-8"))
    assert roo_data["openAiBaseUrl"] == "http://localhost:8000/v1"
    assert roo_data["openAiModelId"] == "symphonic-qwen2.5-coder-7b"
    assert roo_data["modelContextWindow"] >= 8192

    continue_data = json.loads(continue_path.read_text(encoding="utf-8"))
    assert len(continue_data["models"]) >= 1
    assert continue_data["models"][0]["apiBase"] == "http://localhost:8000/v1"
    assert continue_data["models"][0]["model"] == "symphonic-qwen2.5-coder-7b"
