# Symphonic Local Agentic Orchestrator

Hexagonal local agentic orchestrator (FastAPI + Python 3.12) engineered for a strict **6 GB VRAM / 8 GB Docker RAM** envelope on WSL2 (`llama-server`, `Qdrant`, `Infinity`, `FalkorDB`, `Arize Phoenix`).

## Key Capabilities

- **5-Layer Hexagonal Architecture (`domain`, `ports`, `application`, `adapters`, `presentation`)**: Zero infrastructure imports in domain/application layers; strict SRP (`<= 200` lines per file).
- **9-Stage Chain-of-Responsibility Pipeline (`S1`–`S9`)**:
  - `S1` History Sanitizer & `S2` Bilingual Persian-to-English Prompt Transpiler
  - `S3` Semantic Intent & TechStack Router (PHP/Laravel, JS/TS/React/Inertia/Tailwind, Go, Python/AI/Data, Databases, DevOps)
  - `S4` DAG Task Planner & Episodic Memory Folding (Redis/FalkorDB)
  - `S5`–`S6` Black-Box Dependency Contract Harvester & Read Interceptor (Tree-sitter + FalkorDB)
  - `S7` Two-Stage Hybrid RAG Retriever (`Qdrant` + `Infinity` Reranker across **32,665 chunks / 28 categories**; see `../DOCS_CATALOG.md`)
  - `S8` 3-Strike SHA-256 Circuit Breaker Guard
  - `S9` KV-Cache-Aligned Prompt Compiler (`KvAlignedPromptCompiler`): preserves incoming IDE `system` prompts & XML tool schemas (e.g., Roo Code `<read_file>`, `<write_to_file>`, `<attempt_completion>`) in Block 1 and trims dynamic blocks safely within `TokenBudget`.
- **Hybrid AST Stream Guard (`ast_stream_guard.py`)**: Buffers streamed code blocks, validates syntax via Tree-sitter, and performs targeted micro-repair before delivery.
- **Per-Prompt Execution Trace (`logs/` + `PromptTraceLogger`)**: Every `/v1/chat/completions` request writes a dedicated `.md` trace file in `logs/` recording all stage timings/diffs, retrieved RAG chunks, compiled messages, and model thinking (`<think>` & `reasoning_content`).

## Quick Commands

```powershell
# Run full Phase 12 gate (mypy --strict, SRP line limits, IDE configs, 92 tests)
py scripts/verify_phase.py --phase 12

# Incrementally ingest a new documentation subfolder into Qdrant
py scripts/ingest_docs.py --docs-dir docs_corpus/<category>/<subfolder>
```
