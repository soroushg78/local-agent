#!/usr/bin/env python3
"""CLI utility for ingesting technical documentation into Qdrant and verifying retrieval."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path

# Add orchestrator to python path
sys.path.insert(0, os.path.abspath("orchestrator"))

from src.adapters.embedding.infinity_adapter import InfinityAdapter
from src.adapters.parser.markdown_chunker import MarkdownChunker
from src.adapters.vector.qdrant_adapter import QdrantAdapter
from src.application.services.doc_ingestion_service import DocIngestionService
from src.domain.value_objects.intent_type import TechStack


async def run_ingestion(
    docs_dir: str,
    qdrant_host: str,
    qdrant_port: int,
    infinity_url: str,
    in_memory: bool = False,
) -> int:
    """Ingests documentation corpus and validates hybrid search and reranking."""
    print(f"Ingesting documentation from: {docs_dir}")
    chunker = MarkdownChunker()
    infinity = InfinityAdapter(base_url=infinity_url, in_memory=in_memory)
    qdrant = QdrantAdapter(host=qdrant_host, port=qdrant_port, in_memory=in_memory)
    service = DocIngestionService(chunker, infinity, qdrant)

    total_chunks = await service.ingest_directory(docs_dir)
    print(f"Successfully indexed {total_chunks} documentation chunks.")

    # Validation retrieval test
    test_query = "Worker Pool Pattern in Go goroutines"
    print(f"\nTesting hybrid search + reranking query: '{test_query}'...")
    query_vec = await infinity.embed_query(test_query)
    candidates = await qdrant.hybrid_search(
        query_text=test_query,
        query_vector=query_vec,
        stacks=[TechStack.GOLANG],
        limit=15,
    )
    print(f"Found {len(candidates)} vector candidates.")
    reranked = await infinity.rerank(test_query, candidates, top_k=3)

    print(f"\nTop {len(reranked)} Reranked Chunks:")
    for i, c in enumerate(reranked, 1):
        score_str = f"{c.rerank_score:.4f}" if c.rerank_score is not None else "N/A"
        print(f"  {i}. [{c.stack.value}] {c.source_path} ({c.heading}) -> Score: {score_str}")
        print(f"     Threshold (>= 0.75): {'PASS' if c.passes_threshold(0.75) else 'FAIL'}")

    return total_chunks


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest docs into Qdrant for Symphonic RAG")
    parser.add_argument("--docs-dir", default="docs_corpus", help="Path to markdown docs corpus")
    parser.add_argument("--qdrant-host", default="localhost", help="Qdrant host")
    parser.add_argument("--qdrant-port", type=int, default=6333, help="Qdrant port")
    parser.add_argument("--infinity-url", default="http://localhost:7997", help="Infinity URL")
    parser.add_argument("--in-memory", action="store_true", help="Force in-memory store")
    args = parser.parse_args()

    total = asyncio.run(
        run_ingestion(
            docs_dir=args.docs_dir,
            qdrant_host=args.qdrant_host,
            qdrant_port=args.qdrant_port,
            infinity_url=args.infinity_url,
            in_memory=args.in_memory,
        )
    )
    if total <= 0:
        print("Error: No documents ingested.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
