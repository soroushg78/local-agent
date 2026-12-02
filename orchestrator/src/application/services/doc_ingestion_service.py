"""Application service coordinating document chunking, embedding, and vector storage."""

from __future__ import annotations

import logging
from pathlib import Path

from src.adapters.parser.markdown_chunker import MarkdownChunker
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
            batch = chunks[start : start + batch_size]
            texts = [chunk.content for chunk in batch]
            embeddings = await self._embedding_provider.embed_texts(texts)
            total_saved += await self._vector_store.upsert_chunks(batch, embeddings)

        logger.info("Ingested %d chunks for %s (%s)", total_saved, rel_path, stack.value)
        return total_saved

    async def ingest_directory(self, docs_dir: Path | str, batch_size: int = 32) -> int:
        """Scans docs_dir recursively for markdown files and ingests them into vector store."""
        root = Path(docs_dir)
        if not root.is_dir():
            logger.warning("DocIngestionService: directory %s does not exist.", root)
            return 0

        total_chunks = 0
        md_files = sorted(set(list(root.rglob("*.md")) + list(root.rglob("*.markdown"))))
        for file_path in md_files:
            stack = resolve_stack_from_path(file_path, root)
            count = await self.ingest_file(file_path, stack, batch_size=batch_size)
            total_chunks += count

        return total_chunks
