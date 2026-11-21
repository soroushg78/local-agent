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
    "laravel": TechStack.LARAVEL,
    "php": TechStack.LARAVEL,
    "react": TechStack.REACT,
    "typescript": TechStack.TYPESCRIPT,
    "inertia": TechStack.INERTIA,
}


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

    async def ingest_file(self, file_path: Path | str, stack: TechStack) -> int:
        """Reads a single markdown file, chunks it, generates embeddings, and saves to vector store."""
        path = Path(file_path)
        if not path.is_file():
            logger.warning("DocIngestionService: file %s does not exist.", path)
            return 0

        content = path.read_text(encoding="utf-8")
        rel_path = path.as_posix()
        chunks = self._chunker.chunk_document(content, source_path=rel_path, stack=stack)
        if not chunks:
            return 0

        texts = [chunk.content for chunk in chunks]
        embeddings = await self._embedding_provider.embed_texts(texts)
        count = await self._vector_store.upsert_chunks(chunks, embeddings)
        logger.info("Ingested %d chunks for %s (%s)", count, rel_path, stack.value)
        return count

    async def ingest_directory(self, docs_dir: Path | str, batch_size: int = 32) -> int:
        """Scans docs_dir recursively for markdown files and ingests them into vector store."""
        root = Path(docs_dir)
        if not root.is_dir():
            logger.warning("DocIngestionService: directory %s does not exist.", root)
            return 0

        total_chunks = 0
        md_files = sorted(list(root.rglob("*.md")) + list(root.rglob("*.markdown")))
        for file_path in md_files:
            parent_name = file_path.parent.name.lower()
            stack = _STACK_FOLDER_MAP.get(parent_name, TechStack.UNKNOWN)
            count = await self.ingest_file(file_path, stack)
            total_chunks += count

        return total_chunks
