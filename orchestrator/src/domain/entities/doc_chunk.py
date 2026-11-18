"""Documentation chunk entity for Two-Stage Hybrid RAG retrieval (Stage 7)."""

from __future__ import annotations

from dataclasses import dataclass

from src.domain.value_objects.intent_type import TechStack


@dataclass(frozen=True, slots=True)
class DocChunk:
    """Immutable documentation chunk retrieved from Qdrant and scored by Infinity Reranker."""

    chunk_id: str
    content: str
    source_path: str
    stack: TechStack
    heading: str = ""
    dense_score: float = 0.0
    rerank_score: float | None = None
    metadata: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        if not self.chunk_id.strip():
            raise ValueError("DocChunk.chunk_id must not be empty.")
        if not self.content.strip():
            raise ValueError("DocChunk.content must not be empty.")
        if not self.source_path.strip():
            raise ValueError("DocChunk.source_path must not be empty.")

    def with_rerank_score(self, score: float) -> DocChunk:
        """Returns an immutable copy updated with the cross-encoder rerank score."""
        return DocChunk(
            chunk_id=self.chunk_id,
            content=self.content,
            source_path=self.source_path,
            stack=self.stack,
            heading=self.heading,
            dense_score=self.dense_score,
            rerank_score=score,
            metadata=self.metadata,
        )

    def passes_threshold(self, min_score: float = 0.75) -> bool:
        """Returns True if rerank_score (or dense_score fallback) meets the threshold."""
        score = self.rerank_score if self.rerank_score is not None else self.dense_score
        return score >= min_score

    def render_prompt_block(self) -> str:
        """Formats this chunk cleanly for Block 3 prompt injection."""
        header = f"### [{self.stack.value}] {self.source_path}"
        if self.heading.strip():
            header = f"{header} — {self.heading.strip()}"
        return f"{header}\n{self.content.strip()}"
