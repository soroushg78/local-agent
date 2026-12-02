"""Application service coordinating document chunking, embedding, and vector storage."""

from __future__ import annotations

import logging
from pathlib import Path

from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack
from src.ports.outbound.embedding_port import IEmbeddingProvider
from src.ports.outbound.vector_store_port import IVectorStore

logger = logging.getLogger(__name__)

_STACK_FOLDER_MAP: dict[str, TechStack] = {
    "golang": TechStack.GOLANG,
    "go": TechStack.GOLANG,
    "php": TechStack.PHP,
    "laravel": TechStack.LARAVEL,
    "javascript": TechStack.JAVASCRIPT,
    "js": TechStack.JAVASCRIPT,
    "react": TechStack.REACT,
    "typescript": TechStack.TYPESCRIPT,
    "inertia": TechStack.INERTIA,
    "python": TechStack.PYTHON,
    "py": TechStack.PYTHON,
    "fastapi": TechStack.PYTHON,
    "pytorch": TechStack.PYTHON,
    "torch": TechStack.PYTHON,
    "pandas": TechStack.PYTHON,
    "polars": TechStack.PYTHON,
    "pydantic": TechStack.PYTHON,
    "httpx": TechStack.PYTHON,
    "data_stack": TechStack.PYTHON,
    "numpy": TechStack.PYTHON,
    "plotly": TechStack.PYTHON,
    "seaborn": TechStack.PYTHON,
    "sklearn": TechStack.PYTHON,
    "scikit-learn": TechStack.PYTHON,
    "sqlalchemy": TechStack.PYTHON,
    "duckdb": TechStack.PYTHON,
    "tailwind": TechStack.TAILWIND,
    "tailwindcss": TechStack.TAILWIND,
    "devops": TechStack.DEVOPS,
    "docker": TechStack.DEVOPS,
    "nginx": TechStack.DEVOPS,
    "apache": TechStack.DEVOPS,
    "linux_bash": TechStack.DEVOPS,
    "linux": TechStack.DEVOPS,
    "bash": TechStack.DEVOPS,
    "mongodb": TechStack.MONGODB,
    "mongo": TechStack.MONGODB,
    "postgresql": TechStack.POSTGRESQL,
    "postgres": TechStack.POSTGRESQL,
    "mysql": TechStack.MYSQL,
    "sqlite": TechStack.SQLITE,
}


def resolve_stack_from_path(file_path: Path, root_dir: Path) -> TechStack:
    """Resolves the most specific TechStack from nested folder hierarchy."""
    try:
        rel_parts = file_path.relative_to(root_dir).parts[:-1]
    except ValueError:
        rel_parts = (file_path.parent.name,)

    for segment in reversed(rel_parts):
        stack = _STACK_FOLDER_MAP.get(segment.lower())
        if stack is not None:
            return stack

    for segment in reversed(file_path.resolve().parts[:-1]):
        stack = _STACK_FOLDER_MAP.get(segment.lower())
        if stack is not None:
            return stack
    return TechStack.UNKNOWN


class DocIngestionService:
    """Orchestrates parsing Markdown docs, computing embeddings, and storing in vector DB."""

    def __init__(
        self,
        chunker: MarkdownChunker,
        embedding_provider: IEmbeddingProvider,
        vector_store: IVectorStore,
    ) -> None:
        self._chunker = chunker
        self._embedding_provider = embedding_provider
        self._vector_store = vector_store

    async def _flush_batch(self, chunks: list[DocChunk]) -> int:
        if not chunks:
            return 0
        texts = [chunk.content for chunk in chunks]
        embeddings = await self._embedding_provider.embed_texts(texts)
        return await self._vector_store.upsert_chunks(chunks, embeddings)

    async def ingest_file(
        self,
        file_path: Path | str,
        stack: TechStack,
        batch_size: int = 32,
    ) -> int:
        """Reads a markdown file, chunks it, embeds in batches, and saves to vector store."""
        path = Path(file_path)
        if not path.is_file():
            logger.warning("DocIngestionService: file %s does not exist.", path)
            return 0

        content = path.read_text(encoding="utf-8")
        rel_path = path.as_posix()
        chunks = self._chunker.chunk_document(content, source_path=rel_path, stack=stack)
        if not chunks:
            return 0

        total_saved = 0
        for start in range(0, len(chunks), batch_size):
            total_saved += await self._flush_batch(chunks[start : start + batch_size])

        logger.info("Ingested %d chunks for %s (%s)", total_saved, rel_path, stack.value)
        return total_saved

    async def ingest_directory(self, docs_dir: Path | str, batch_size: int = 64) -> int:
        """Scans docs_dir recursively and ingests markdown chunks in global batches."""
        root = Path(docs_dir)
        if not root.is_dir():
            logger.warning("DocIngestionService: directory %s does not exist.", root)
            return 0

        total_chunks = 0
        pending: list[DocChunk] = []
        md_files = sorted(set(list(root.rglob("*.md")) + list(root.rglob("*.markdown"))))
        for file_path in md_files:
            stack = resolve_stack_from_path(file_path, root)
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            chunks = self._chunker.chunk_document(content, source_path=file_path.as_posix(), stack=stack)
            pending.extend(chunks)
            while len(pending) >= batch_size:
                total_chunks += await self._flush_batch(pending[:batch_size])
                pending = pending[batch_size:]

        if pending:
            total_chunks += await self._flush_batch(pending)

        return total_chunks
