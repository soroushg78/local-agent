# Python Data Libraries: Pydantic v2, Polars, Pandas & NumPy

## Pydantic v2 (`BaseModel`, `BaseSettings`, Validators & `model_validator`)
Pydantic v2 executes validation in Rust (`pydantic-core`), supporting strict schemas, environment loading via `BaseSettings`, computed fields, and `@field_validator` / `@model_validator`.

```python
from pydantic import BaseModel, Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    qdrant_host: str = "localhost"
    qdrant_port: int = Field(default=6333, ge=1, le=65535)


class ChunkInput(BaseModel):
    chunk_id: str
    content: str
    score: float = Field(default=0.0, ge=0.0, le=1.0)

    @field_validator("content")
    @classmethod
    def must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("content must not be empty")
        return v

    @model_validator(mode="after")
    def verify_consistency(self) -> "ChunkInput":
        if len(self.chunk_id) < 2:
            raise ValueError("chunk_id too short")
        return self
```

## Polars LazyFrames & High-Speed Vectorized Data Pipelines
Polars optimizes query plans (predicate/projection pushdown) before scanning datasets in parallel Rust threads, making it dramatically faster and more memory-efficient than row loops.

```python
import polars as pl


def summarize_telemetry(path: str) -> pl.DataFrame:
    return (
        pl.scan_parquet(path)
        .filter(pl.col("latency_ms") > 0)
        .group_by("stage_name")
        .agg(
            pl.len().alias("request_count"),
            pl.col("latency_ms").mean().alias("avg_latency_ms"),
            pl.col("latency_ms").quantile(0.95).alias("p95_latency_ms"),
        )
        .sort("avg_latency_ms", descending=True)
        .collect()
    )
```

## Pandas Tabular Cleaning, Merge & Rolling Aggregations
Prefer vectorized Pandas column operations, `.assign()`, `.loc[]`, and `pd.merge()` instead of `.iterrows()`.

```python
import pandas as pd


def compute_stage_stats(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = (
        df.dropna(subset=["session_id", "tokens"])
        .assign(tokens=lambda d: pd.to_numeric(d["tokens"], errors="coerce").fillna(0))
    )
    return (
        cleaned.groupby("session_id", as_index=False)["tokens"]
        .agg(["sum", "mean", "count"])
        .reset_index()
    )
```

## NumPy Vectorized Math & Batch Cosine Similarity
Compute normalized vector similarity matrices across embeddings using `np.linalg.norm` and matrix multiplication (`@`) instead of Python loops.

```python
import numpy as np


def batch_cosine_similarity(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    q_norm = query / np.maximum(np.linalg.norm(query), 1e-12)
    m_norms = np.maximum(np.linalg.norm(matrix, axis=1, keepdims=True), 1e-12)
    return (matrix / m_norms) @ q_norm
```
