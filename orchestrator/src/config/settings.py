"""Application settings loaded from environment variables via Pydantic BaseSettings."""

from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Typed runtime configuration for Symphonic Local Agentic Orchestrator."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Core Orchestrator
    environment: str = Field(default="development")
    log_level: str = Field(default="INFO")
    prompt_logs_dir: str = Field(default="logs")
    orchestrator_port: int = Field(default=8000, ge=1, le=65535)
    served_model_name: str = Field(default="symphonic-qwen2.5-coder-7b")

    # llama-server (GPU Dedicated Inference Engine)
    llama_server_url: str = Field(default="http://llama-server:8080")
    llama_model_filename: str = Field(default="qwen2.5-coder-7b-instruct-q4_k_m.gguf")
    llama_context_size: int = Field(default=8192, ge=2048)
    llama_timeout_seconds: float = Field(default=120.0, gt=0.0)
    transpiler_max_tokens: int = Field(default=300, ge=32, le=1024)
    transpiler_timeout_seconds: float = Field(default=30.0, gt=0.0)

    # Downstream Services (wired progressively in Phases 4-9)
    falkordb_host: str = Field(default="falkordb")
    falkordb_port: int = Field(default=6379)
    redis_url: str = Field(default="redis://falkordb:6379/0")
    qdrant_host: str = Field(default="qdrant")
    qdrant_port: int = Field(default=6333)
    infinity_url: str = Field(default="http://infinity:7997")
    phoenix_ui_url: str = Field(default="http://phoenix:6006")
    otel_exporter_otlp_endpoint: str = Field(default="http://phoenix:4317")

    # Security: Local-only CORS
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:8000",
            "http://127.0.0.1:8000",
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:6006",
            "http://127.0.0.1:6006",
        ]
    )
