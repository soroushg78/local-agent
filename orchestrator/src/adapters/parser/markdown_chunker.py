"""Markdown document chunker preserving fenced code blocks and section headers."""

from __future__ import annotations

import hashlib
import re
from src.domain.entities.doc_chunk import DocChunk
from src.domain.value_objects.intent_type import TechStack

_HEADER_RE = re.compile(r"^(#{1,6})\s+(.+)$")
_CODE_FENCE_RE = re.compile(r"^```")


class MarkdownChunker:
    """Chunks Markdown text into DocChunks without breaking fenced code blocks."""

    def __init__(self, max_chunk_chars: int = 1200) -> None:
        self._max_chunk_chars = max_chunk_chars

    def chunk_document(
        self,
        content: str,
        source_path: str,
        stack: TechStack,
    ) -> list[DocChunk]:
        """Parses Markdown text and returns a sequence of atomic DocChunks."""
        if not content.strip():
            return []

        blocks = self._split_into_blocks(content)
        chunks: list[DocChunk] = []
        current_heading = ""
        current_buffer: list[str] = []
        current_chars = 0
        chunk_index = 0

        for block_heading, block_text in blocks:
            if block_heading:
                current_heading = block_heading

            block_len = len(block_text)
            if current_buffer and (current_chars + block_len > self._max_chunk_chars):
                chunk = self._build_chunk(
                    "\n\n".join(current_buffer),
                    source_path,
                    stack,
                    current_heading,
                    chunk_index,
                )
                chunks.append(chunk)
                chunk_index += 1
                current_buffer = []
                current_chars = 0

            current_buffer.append(block_text)
            current_chars += block_len

        if current_buffer:
            chunk = self._build_chunk(
                "\n\n".join(current_buffer),
                source_path,
                stack,
                current_heading,
                chunk_index,
            )
            chunks.append(chunk)

        return chunks

    def _split_into_blocks(self, content: str) -> list[tuple[str, str]]:
        """Splits document lines into structural blocks preserving fenced code."""
        lines = content.splitlines()
        blocks: list[tuple[str, str]] = []
        current_block: list[str] = []
        current_heading = ""
        in_code_fence = False

        for line in lines:
            if _CODE_FENCE_RE.match(line):
                in_code_fence = not in_code_fence
                current_block.append(line)
                continue

            if in_code_fence:
                current_block.append(line)
                continue

            header_match = _HEADER_RE.match(line)
            if header_match:
                if current_block:
                    blocks.append((current_heading, "\n".join(current_block).strip()))
                    current_block = []
                current_heading = header_match.group(2).strip()
                current_block.append(line)
                continue

            if not line.strip() and current_block:
                blocks.append((current_heading, "\n".join(current_block).strip()))
                current_block = []
                continue

            current_block.append(line)

        if current_block:
            text = "\n".join(current_block).strip()
            if text:
                blocks.append((current_heading, text))

        return [(h, t) for h, t in blocks if t]

    def _build_chunk(
        self,
        content: str,
        source_path: str,
        stack: TechStack,
        heading: str,
        index: int,
    ) -> DocChunk:
        """Constructs an immutable DocChunk with deterministic chunk_id."""
        raw_key = f"{source_path}:{index}:{heading}:{content[:64]}"
        chunk_id = hashlib.sha256(raw_key.encode("utf-8")).hexdigest()[:16]
        return DocChunk(
            chunk_id=f"chk_{chunk_id}",
            content=content,
            source_path=source_path,
            stack=stack,
            heading=heading,
            dense_score=0.0,
            rerank_score=None,
            metadata=(("index", str(index)),),
        )
