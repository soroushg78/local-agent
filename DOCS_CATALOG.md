# Symphonic RAG Documentation Catalog (`DOCS_CATALOG.md`)

> **Single-file index for AI agents and developers.** Read this file instead of scanning `docs_corpus/` (4,307 files, 916,852 lines).

---

## 1. Vector Store Overview
- **Collection:** `symphonic_docs` on Qdrant (`http://localhost:6333`)
- **Embedding Model:** `BAAI/bge-small-en-v1.5` (384 dimensions) via Infinity (`http://localhost:7997`)
- **Chunking Strategy:** `MarkdownChunker` (`max_chunk_chars=1200`, preserves fenced code blocks intact)
- **Total Indexed Chunks:** **32,665** (across **4,307** Markdown files / **916,852** lines)
- **Per-Prompt Traceability:** Every `/v1/chat/completions` turn writes a dedicated trace file in `logs/` recording which chunks (`source_path`, `score`), pipeline stages, and model thoughts were used.

---

## 2. Corpus Directory Map & `TechStack` Routing

| Directory | Contents & Official Source | Files | Lines | Chunks | Qdrant `stack` Tag |
|:---|:---|---:|---:|---:|:---|
| `docs_corpus/php/core/` | Official `php/doc-en` (language, OOP, attributes, enums, fibers, SPL, PDO, arrays, strings, datetime, JSON) + PHP 8.4 guides | 994 | 27,267 | 1,648 | `php` |
| `docs_corpus/php/laravel/` | Official `laravel/docs` (`12.x`: routing, controllers, validation, Eloquent, queues, cache, auth, testing) | 30 | 34,445 | 1,154 | `laravel` |
| `docs_corpus/javascript/core/` | Official MDN JavaScript (`mdn/content`) + TypeScript Handbook (`microsoft/TypeScript-Website`) | 293 | 69,046 | 2,678 | `javascript` |
| `docs_corpus/javascript/react/` | Official React 19 (`reactjs/react.dev`: `learn` + `reference`) | 186 | 95,427 | 2,903 | `react` |
| `docs_corpus/javascript/inertia/` | Official Inertia.js v2 (`inertiajs/docs/v2`) + Laravel/React patterns | 47 | 12,779 | 385 | `inertia` |
| `docs_corpus/javascript/tailwindcss/` | Official Tailwind CSS docs (`tailwindlabs/tailwindcss.com` with utility-class CSS tables) | 197 | 34,123 | 786 | `tailwind` |
| `docs_corpus/golang/` | Official Go (`golang/website`: Effective Go, tutorials, `database/sql`, modules, security, GC) | 76 | 23,991 | 944 | `golang` |
| `docs_corpus/python/core/` | Official CPython (`Doc/tutorial` + `Doc/reference`) + typing/asyncio/pytest guides | 30 | 19,666 | 708 | `python` |
| `docs_corpus/python/fastapi/` | Official `fastapi/fastapi` (`tutorial` + `advanced` with inlined `docs_src` code) | 88 | 22,033 | 700 | `python` |
| `docs_corpus/python/pydantic/` | Official Pydantic v2 (`pydantic/pydantic` concepts & core API) | 25 | 12,484 | 396 | `python` |
| `docs_corpus/python/polars/` | Official Polars User Guide (`pola-rs/polars` with inlined Python snippets) | 72 | 8,347 | 337 | `python` |
| `docs_corpus/python/pandas/` | Official Pandas User Guide (`pandas-dev/pandas`) | 29 | 31,276 | 853 | `python` |
| `docs_corpus/python/httpx/` | Official HTTPX docs (`encode/httpx`) | 23 | 3,761 | 130 | `python` |
| `docs_corpus/python/pytorch/` | Official `pytorch/pytorch` (`notes`) + `pytorch/tutorials` (`beginner` + `intermediate`) | 113 | 45,825 | 1,658 | `python` |
| `docs_corpus/python/numpy/` | Official NumPy User Guide (`numpy/numpy`) | 38 | 14,951 | 531 | `python` |
| `docs_corpus/python/plotly/` | Official Plotly Python docs (`plotly/plotly.py`) | 159 | 37,424 | 1,344 | `python` |
| `docs_corpus/python/seaborn/` | Official Seaborn tutorials & API notebooks (`mwaskom/seaborn`) | 90 | 6,376 | 164 | `python` |
| `docs_corpus/python/sklearn/` | Official Scikit-learn User Guide (`scikit-learn/scikit-learn`) | 45 | 25,037 | 1,076 | `python` |
| `docs_corpus/python/sqlalchemy/` | Official SQLAlchemy 2.0 ORM & Core docs (`sqlalchemy/sqlalchemy`) | 95 | 37,439 | 1,433 | `python` |
| `docs_corpus/python/data_stack/` | Curated reference guides: DuckDB, PyArrow, Qdrant, Redis, FalkorDB | 3 | 246 | 9 | `python` |
| `docs_corpus/databases/mongodb/` | Official MongoDB Manual (`mongodb/docs`: CRUD, aggregation, indexes, operators, modeling) | 1,134 | 200,609 | 5,913 | `mongodb` |
| `docs_corpus/databases/postgresql/` | Official PostgreSQL SGML docs (`postgres/postgres`: SQL, JSON/JSONB, GIN/GiST, MVCC, CTEs, PL/pgSQL) | 65 | 38,405 | 1,975 | `postgresql` |
| `docs_corpus/databases/mysql/` | MariaDB/MySQL SQL Knowledge Base + PlanetScale + InnoDB/JSON tuning guides | 98 | 14,832 | 666 | `mysql` |
| `docs_corpus/databases/sqlite/` | Official `sqlite.org` reference + `sqlite/sqlite` (`SELECT`, `WITH`, `FTS5`, `JSON`, `WAL`, `PRAGMA`) | 39 | 16,345 | 847 | `sqlite` |
| `docs_corpus/devops/docker/` | Official Docker (`docker/docs`: Compose, Build, Networking, Storage, Dockerfile & CLI references) | 183 | 39,258 | 1,369 | `devops` |
| `docs_corpus/devops/nginx/` | Official Nginx (`nginx/documentation`: Admin Guide, Reverse Proxy, Load Balancing, SSL/TLS, Technical Specs) | 79 | 20,458 | 949 | `devops` |
| `docs_corpus/devops/apache/` | Official Apache HTTP Server (`apache/httpd`: VirtualHosts, `mod_rewrite`, `mod_proxy`, `mod_ssl`, `.htaccess`, `core`) | 56 | 15,582 | 555 | `devops` |
| `docs_corpus/devops/linux_bash/` | Official GNU Bash Reference Manual + thematic Linux/DevOps CLI guides (`systemd`, `ssh`, `ufw`, `chmod`, `awk`, `sed`, `tar`) | 20 | 9,420 | 554 | `devops` |
| **Total** | **28 Categories** | **4,307** | **916,852** | **32,665** | — |

---

## 3. How Stack Routing Works (`s3_intent_router.py` -> `s7_hybrid_rag_retriever.py`)
- **Language / Framework Detection:** Stage 3 inspects file extensions (`.go`, `.php`, `.blade.php`, `.js`, `.ts`, `.tsx`, `.py`, `.sh`, `.bash`, `.conf`, `Dockerfile`, `.htaccess`, `.sql`, `.sqlite3`) and keywords (`laravel`, `inertia`, `react`, `tailwind`, `pytorch`, `plotly`, `seaborn`, `sklearn`, `sqlalchemy`, `fastapi`, `docker`, `nginx`, `apache`, `bash`, `systemd`, `mongodb`, `postgresql`, `mysql`, `sqlite`, etc.).
- **Multi-Stack Expansion:**
  - `.php` / `laravel` queries search both `laravel` and `php`.
  - `.ts` / `.tsx` / `react` / `inertia` queries also include `javascript`.
  - Generic `.sql` or generic SQL queries (when no specific DB is named) search `postgresql`, `mysql`, and `sqlite` together.
  - Unknown/general queries (`TechStack.UNKNOWN`) drop the stack filter and search across all 32,665 chunks.

---

## 4. Incremental Ingestion (Adding New Docs Without Re-chunking Everything)
`DocIngestionService.resolve_stack_from_path()` checks ancestor directories, and `QdrantAdapter` uses deterministic `SHA-256` point IDs (`chunk_id`). To index **only** a new subfolder:
```powershell
py scripts/ingest_docs.py --docs-dir docs_corpus/<category>/<new_subfolder>
```
Or via REST API:
```http
POST http://localhost:8000/admin/ingest-docs
{"docs_dir": "/app/docs_corpus/<category>/<new_subfolder>"}
```

---

## 5. Remaining Optional Additions (Not Indexed)
- **Kubernetes / Terraform:** Not included (local Docker Compose + Nginx/Apache + Linux/Bash are covered).
- **DuckDB Full Docs:** Covered concisely in `docs_corpus/python/data_stack/` rather than full `duckdb-web` markdown tree.
