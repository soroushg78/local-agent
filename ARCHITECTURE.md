# 🏛️ Symphonic Local Agentic Orchestrator (`ARCHITECTURE.md`)

> **نقش این سند:** این فایل «تنها منبع حقیقت» (Single Source of Truth) و قرارداد معماری سیستم ارکستراسیون ایجنتیک لوکال است. هر ایجنت برنامه‌نویسی (مانند Antigravity) که روی این مخزن کار می‌کند، **موظف است** تمام قوانین معماری (Hexagonal / Ports & Adapters)، اصل تک‌مسئولیتی (SRP)، الگوی کپسوله‌سازی جعبه‌سیاه (Black-Box Dependency Contracts)، ترجمه‌ی معنایی پرامپت و محدودیت‌های سخت‌افزاری تعریف‌شده در این سند را مو به مو پیاده‌سازی کند.

---

## ۱. مشخصات سخت‌افزار هدف و بودجه‌بندی سخت‌گیرانه منابع (Hardware Envelope)

این سیستم برای اجرا روی مشخصات سخت‌افزاری زیر مهندسی شده است:
* **GPU:** NVIDIA GeForce RTX 3050 Laptop (6GB VRAM) — *سقف مجاز مصرف در WSL2 (با کسر ~850MB مصرف WDDM ویندوز ۱۱): حداکثر **5.10 GB***
* **CPU:** Intel Core i5-13450HX (10 Cores / 16 Threads)
* **RAM:** 24GB DDR5 (سقف تخصیص کل به کانتینرهای داکر: **8 GB**)
* **Target Stacks (RAG & AST):** Go, PHP 8.4 / Laravel 12, JS/TS, React 19, Inertia.js v2, Tailwind CSS, Python (FastAPI, Pydantic, Polars, Pandas, PyTorch, NumPy, Plotly, Seaborn, Scikit-learn, SQLAlchemy), Databases (MongoDB, PostgreSQL, MySQL, SQLite), DevOps (Docker, Nginx, Apache, Linux/Bash).

### قانون طلایی تخصیص منابع:
1. **انحصار ۱۰۰٪ VRAM برای `llama-server`:** هیچ کانتینر دیگری حق دسترسی به GPU ندارد.
2. **فرمول ریاضی VRAM (ضمانت عدم وقوع OOM در WSL2):**
   * **مدل اصلی پیشنهادی:** `Qwen2.5-Coder-7B-Instruct-IQ4_XS.gguf` (حجم **۴.۲۵ گیگابایت**) یا `Q4_K_M` (حجم **۴.۶۸ گیگابایت**).
   * **پنجره کانتکست (`-c`):** `12288` توکن (با مدل `IQ4_XS`) یا `8192` توکن (با مدل `Q4_K_M`).
   * **کوانتایز حافظه کش (`KV Cache`):** فلگ `-fa on -ctk q8_0 -ctv q8_0` (مصرف کش: ~۳۸۰ مگابایت).
   * **مجموع مصرف VRAM:** حداکثر **~۴.۷۵ تا ۵.۰۰ گیگابایت** (کاملاً ایمن و بدون سرریز به RAM).

---

## ۲. اصول بنیادین معماری نرم‌افزار (Hexagonal, SOLID & Encapsulation)

کدهای سرویس `orchestrator` (مبتنی بر Python 3.12 و FastAPI) **ممنوع است** که به صورت فلت (Flat) یا اسپاگتی نوشته شوند:

1. **معماری هگزاگونال (Ports & Adapters / Onion Architecture):**
   * لایه‌های `domain` و `application` مطلقاً هیچ ایمپورتی از کتابخانه‌های زیرساختی (`qdrant-client`, `redis`, `falkordb`, `httpx`, `tree-sitter`) ندارند.
   * تمام سرویس‌های بیرونی پشت اینترفیس‌های `typing.Protocol` در لایه‌ی `ports` قرار دارند تا با تغییر یک مقدار در `.env`، کل موتور LLM، دیتابیس وکتوری، دیتابیس گرافی یا مترجم پرامپت قابل تعویض باشد.
2. **اصل تک‌مسئولیتی سخت‌گیرانه (Strict SRP):**
   * هر فایل و کلاس فقط **یک وظیفه‌ی اتمی** دارد و نباید از ۲۰۰ خط تجاوز کند.
3. **اصل کپسوله‌سازی جعبه‌سیاه (Black-Box Dependency Contracts):**
   * ایجنت هنگام ویرایش فایل `A` که به فایل `B` وابسته است، **هرگز** نباید بدنه‌ی داخلی توابع فایل `B` را ببیند.
   * فایل `B` صرفاً به صورت یک **قرارداد API جعبه‌سیاه** (شامل Docblock/توضیح کارکرد + Signature توابع + تایپ‌های ورودی/خروجی) به مدل ارائه می‌شود. این قانون هم در مرحله تزریق کانتکست و هم در سطح رهگیری ابزارهای IDE (`<read_file>`) اعمال می‌شود.
4. **الگوی زنجیره وظایف (Chain of Responsibility Pipeline):**
   * هر درخواست ورودی از IDE از یک پایپ‌لاین ۹ مرحله‌ای (`IPipelineStage`) عبور می‌کند که شیء `PipelineContext` را مرحله‌به‌مرحله پالایش و تکمیل می‌کند.

---

## ۳. نقشه جریان داده و معماری کلان (System Blueprint)

```text
+---------------------------------------------------------------------------------------+
|                        VS CODE IDE (Roo Code Agent + Continue FIM)                    |
|              Roo Code Base URL: http://localhost:8000/v1 (Orchestrator)               |
|              Continue Tab URL : http://localhost:8080/v1 (Direct llama-server)        |
+-------------------------------------------+-------------------------------------------+
                                            |
                                            | OpenAI Chat Completion Request (SSE)
                                            v
+=======================================================================================+
|                       FASTAPI HEXAGONAL ORCHESTRATOR (Port 8000)                      |
|                                                                                       |
|  [Presentation Layer]                                                                 |
|   ├── OpenAICompatController (/v1/chat/completions)                                   |
|   └── CockpitHudWebSocket (/hud/ws) ──────────────────────> [Live Web Dashboard :8000]|
|                                                                                       |
|  [Application Pipeline Layer - Chain of Responsibility (IPipelineStage)]              |
|   │                                                                                   |
|   ├── Stage 1: IdeHistorySanitizerStage   (حذف محتوای فایل‌های قدیمی و کوتاه‌سازی لاگ‌ها) |
|   ├── Stage 2: BilingualPromptTranspiler  (تبدیل پرامپت فارسی به دستور فنی دقیق انگلیسی)|
|   ├── Stage 3: SemanticIntentRouterStage  (تشخیص: DIRECT_EDIT | COMPLEX_DAG | TOOL_ACK)|
|   ├── Stage 4: DagTaskPlannerStage        (شکستن تسک بزرگ، فولد کردن گام‌های قبلی)     |
|   ├── Stage 5: BlackBoxContractHarvester  (استخراج قرارداد API فایل‌های وابسته از گراف) |
|   ├── Stage 6: DependencyReadInterceptor  (مسدود کردن خواندن بدنه فایل‌های غیرهدف در IDE)|
|   ├── Stage 7: HybridRagRetrievalStage    (جستجوی Qdrant + مرتب‌سازی در Infinity CPU)  |
|   ├── Stage 8: CircuitBreakerGuardStage   (انگشت‌نگاری SHA256 اکشن‌ها و شکستن لوپ تکرار)|
|   └── Stage 9: KvAlignedPromptCompiler    (بودجه‌بندی دقیق با Tokenizer بومی و کش VRAM)|
|                                           │                                           |
|  [Outbound Stream Interceptor]            v                                           |
|   └── HybridAstStreamGuard (استریم زنده <thinking>، بافر کردن کد، تست Tree-sitter،    |
|                             تعمیر خودکار خطای سینتکس در پشت صحنه قبل از تحویل به IDE) |
+=============|=============================|=============================|=============+
              | (Ports / Adapters)          | (Ports / Adapters)          | (OTel Traces)
              v                             v                             v
+---------------------------+   +-----------------------+   +---------------------------+
| CPU Knowledge & State     |   | GPU Inference Engine  |   | Telemetry & Observability |
| - FalkorDB (AST + State)  |   | - llama-server :8080  |   | - Arize Phoenix :6006     |
| - Qdrant (Hybrid Vectors) |   | - Qwen2.5-Coder-7B    |   | - Built-in HUD :8000/hud  |
| - Infinity (Embed/Rerank) |   | - KV Cache Q8_0 (12K) |   |                           |
+---------------------------+   +-----------------------+   +---------------------------+
```

---

## ۴. ساختار درختی و غیر فلت پروژه (Strict Directory Structure)

```text
symphonic-agent-orchestrator/
├── ARCHITECTURE.md                         # این سند مرجع
├── DOCS_CATALOG.md                         # فهرست جامع ۲۸ دسته‌بندی مستندات RAG (۳۲,۶۶۵ چانک)
├── PROGRESS.md                             # وضعیت پیشرفت فازها و توسعه‌های پس از فاز ۱۲
├── docker-compose.yml                      # ارکستراسیون ۶ کانتینر زیرساختی
├── .env.example                            # متغیرهای محیطی و تنظیمات قابل تعویض
├── logs/                                   # لاگ اختصاصی هر پرامپت (یک فایل .md به ازای هر درخواست)
├── models/                                 # دایرکتوری مدل‌های GGUF (در فایل‌سیستم لینوکس WSL2)
│   └── qwen2.5-coder-7b-instruct-iq4_xs.gguf
├── docs_corpus/                            # مخزن ۴,۳۰۷ فایل Markdown داکیومنت‌های رسمی (۲۸ دسته)
│   ├── php/ (core, laravel)
│   ├── javascript/ (core, react, inertia, tailwindcss)
│   ├── golang/
│   ├── python/ (core, fastapi, pydantic, polars, pandas, httpx, pytorch, numpy, plotly, seaborn, sklearn, sqlalchemy, data_stack)
│   ├── databases/ (mongodb, postgresql, mysql, sqlite)
│   └── devops/ (docker, nginx, apache, linux_bash)
├── scripts/
│   ├── verify_phase.py                     # اسکریپت تست خودکار هر فاز
│   └── ingest_docs.py                      # اسکریپت CLI برای ایندکس کردن داکیومنت‌ها
└── orchestrator/                           # اپلیکیشن اصلی FastAPI (معماری هگزاگونال)
    ├── Dockerfile
    ├── pyproject.toml
    ├── tests/                              # تست‌های واحد و یکپارچه‌سازی به تفکیک لایه
    └── src/
        ├── main.py                         # Bootstrapper و تزریق وابستگی‌ها (DI Container)
        ├── config/
        │   ├── settings.py                 # تنظیمات Pydantic BaseSettings
        │   ├── container.py                # سیم‌کشی Ports به Adapters (Dependency Injection)
        │   └── pipeline_factory.py         # کارخانه ساخت پایپ‌لاین ۹ مرحله‌ای
        │
        ├── domain/                         # لایه ۱: هسته دامنه (بدون هیچ ایمپورت خارجی)
        │   ├── entities/
        │   │   ├── chat_message.py         # موجودیت پیام، نقش‌ها و تگ‌های XML ابزارهای Roo Code
        │   │   ├── task_node.py            # نودهای گراف تسک (SubTask, TaskStatus, EpisodicSummary)
        │   │   ├── code_contract.py        # موجودیت قرارداد جعبه‌سیاه (FileContract, MethodSignature)
        │   │   └── doc_chunk.py            # قطعه داکیومنت به همراه متادیتا و امتیاز Rerank
        │   ├── value_objects/
        │   │   ├── token_budget.py         # قوانین بودجه‌بندی توکن برای هر بلوک پرامپت
        │   │   ├── action_fingerprint.py   # هش SHA-256 برای تشخیص لوپ تکرار اکشن
        │   │   └── intent_type.py          # Enum انواع نیت (DIRECT, COMPLEX_DAG, TOOL_FEEDBACK)
        │   └── exceptions/
        │       └── domain_exceptions.py    # خطاهای دامنه (CircuitOpenError, SyntaxValidationError)
        │
        ├── ports/                          # لایه ۲: قراردادها و اینترفیس‌ها (Python Protocols)
        │   ├── outbound/
        │   │   ├── llm_provider_port.py    # ILLMProvider (استریم، غیر استریم و JSON Schema)
        │   │   ├── tokenizer_port.py       # ITokenizer (شمارش دقیق توکن‌های مدل هدف)
        │   │   ├── prompt_transpiler_port.py # IPromptTranspiler (تبدیل پرامپت فارسی به انگلیسی فنی)
        │   │   ├── vector_store_port.py    # IVectorStore (جستجوی هیبریدی Dense + Sparse)
        │   │   ├── embedding_port.py       # IEmbeddingProvider & IRerankerProvider
        │   │   ├── graph_store_port.py     # IGraphStore (ذخیره و کوئری قراردادهای کد با Cypher)
        │   │   ├── state_store_port.py     # IStateStore (ذخیره وضعیت DAG و تاریخچه اکشن‌ها)
        │   │   ├── code_parser_port.py     # ICodeParser (استخراج قرارداد جعبه‌سیاه و تست سینتکس)
        │   │   └── telemetry_port.py       # ITelemetrySink (ارسال رویداد به Phoenix و HUD)
        │   └── inbound/
        │       └── pipeline_stage_port.py  # IPipelineStage (قرارداد واحد مراحل پایپ‌لاین)
        │
        ├── application/                    # لایه ۳: منطق کسب‌وکار و ارکستراسیون (Single Responsibility)
        │   ├── context/
        │   │   └── pipeline_context.py     # شیء حامل وضعیت در طول اجرای یک درخواست
        │   ├── stages/                     # مراحل مستقل پایپ‌لاین (هر کلاس یک فایل مجزا)
        │   │   ├── s1_history_sanitizer.py # پاکسازی محتوای فایل‌های قدیمی و Stack Traceها
        │   │   ├── s2_prompt_transpiler.py # تبدیل پرامپت فارسی به دستور فنی دقیق انگلیسی
        │   │   ├── s3_intent_router.py     # تشخیص نوع درخواست و استک فنی فعال
        │   │   ├── s4_dag_planner.py       # شکستن تسک و فولد کردن حافظه اپیزودیک
        │   │   ├── s5_contract_harvester.py # استخراج قرارداد جعبه‌سیاه فایل‌های وابسته (1-Hop)
        │   │   ├── s6_read_interceptor.py  # جایگزینی خروجی read_file فایل‌های وابسته با Contract Stub
        │   │   ├── s7_hybrid_rag_retriever.py # دریافت ۱۵ قطعه از وکتور و انتخاب ۳ قطعه با Reranker
        │   │   ├── s8_circuit_breaker.py   # بررسی تکرار اکشن/خطا و تنظیم پویا Temperature
        │   │   └── s9_prompt_compiler.py   # چیدمان نهایی پرامپت (حفظ System/Tools محیط IDE + کش VRAM و بودجه توکن)
        │   ├── stream/
        │   │   ├── xml_tag_detector.py     # ماشین وضعیت تشخیص تگ‌های <thinking> و <write_to_file>
        │   │   ├── ast_stream_guard.py     # بافر کردن بلوک کد، تست سینتکس و فلاش به IDE
        │   │   └── micro_repair_service.py # درخواست اصلاح خودکار کد در صورت خطای سینتکس
        │   └── services/
        │       ├── doc_ingestion_service.py # سرویس برش هوشمند Markdown و ایندکس در وکتور
        │       └── workspace_indexer_service.py # سرویس اسکن پوشه پروژه و ساخت گراف قراردادها
        │
        ├── adapters/                       # لایه ۴: پیاده‌سازی ابزارهای بیرونی (قابل تعویض)
        │   ├── llm/
        │   │   ├── llama_cpp_adapter.py    # پیاده‌سازی ILLMProvider و ITokenizer برای llama-server
        │   │   └── llm_prompt_transpiler.py # پیاده‌سازی IPromptTranspiler با فراخوانی سریع 0.3s
        │   ├── vector/
        │   │   └── qdrant_adapter.py       # پیاده‌سازی IVectorStore برای Qdrant
        │   ├── embedding/
        │   │   └── infinity_adapter.py     # پیاده‌سازی IEmbeddingProvider برای سرور Infinity
        │   ├── graph_and_state/
        │   │   ├── falkordb_graph_adapter.py # پیاده‌سازی IGraphStore با کوئری‌های Cypher
        │   │   └── redis_state_adapter.py  # پیاده‌سازی IStateStore روی پروتکل Redis در FalkorDB
        │   ├── parser/
        │   │   ├── treesitter_adapter.py   # پیاده‌سازی ICodeParser (tree-sitter >= 0.23)
        │   │   └── markdown_chunker.py     # برش‌دهنده Markdown با حفظ کامل بلوک‌های کد
        │   └── telemetry/
        │       ├── phoenix_otel_adapter.py # ارسال Traceها به Arize Phoenix
        │       ├── websocket_hud_broadcaster.py # ارسال زنده متریک‌ها به داشبورد کاکپیت
        │       └── prompt_trace_logger.py  # ثبت کامل هر پرامپت، مراحل، RAG و فکرهای مدل در logs/
        │
        └── presentation/                   # لایه ۵: ورودی‌های HTTP، WebSocket و رابط گرافیکی
            ├── api/
            │   ├── v1_openai_router.py     # اندپوینت‌های /v1/chat/completions و /v1/models
            │   ├── sse_stream_builder.py   # سازنده استریم SSE و گارد AST خروجی
            │   └── admin_router.py         # اندپوینت‌های مدیریت RAG، ریست کش و ایندکس کد
            ├── schemas/
            │   └── openai_DTOs.py          # مدل‌های Pydantic سازگار با استاندارد OpenAI
            └── hud/
                ├── hud_router.py           # روتر سرو کردن داشبورد زنده روی /hud
                └── templates/
                    └── index.html          # داشبورد گرافیکی تک‌صفحه‌ای (Tailwind + Alpine.js)
```

---

## ۵. جزئیات فنی قراردادها و الگوریتم‌های کلیدی

### ۵.۱. الگوریتم قرارداد جعبه‌سیاه (`Black-Box Contract Stubbing` - Stages 5 & 6)
هدف: ایجنت هنگام ویرایش فایل `A`، فایل‌های وابسته‌ی `B, C` را دقیقاً مانند یک API خارجی ببیند (فقط کاربرد، ورودی و خروجی؛ بدون دیدن کدهای داخلی).
1. **استخراج در `TreeSitterAdapter` (مبتنی بر `tree-sitter >= 0.23`):**
   * استفاده از `Parser(Language(language_capsule))` (عدم استفاده از متدهای منسوخ `build_library`).
   * برای هر فایل Go، PHP/Laravel و TS/React، موارد زیر استخراج و به صورت یک `FileContract` فشرده تولید می‌شود:
     * کامنت/Docblock بالای فایل یا کلاس (توضیح اینکه این ماژول چیکار می‌کند).
     * تعاریف `struct`, `interface`, `type`, `class` و پراپرتی‌های عمومی.
     * امضای کامل متدها و توابع عمومی (`Signature`) به همراه Docblock بالای هر متد.
     * **قانون سخت‌گیرانه:** تمام گره‌های `block` / `compound_statement` (بدنه‌ی داخلی توابع) حذف و با `{ /* implementation hidden */ }` جایگزین می‌شوند.
2. **تزریق در `s5_contract_harvester.py`:**
   * با یک کوئری Cypher به FalkorDB، همسایه‌های درجه ۱ (`1-Hop`) فایلِ در حال ویرایش استخراج شده و به صورت بلوک `[DEPENDENCY API CONTRACTS]` وارد کانتکست می‌شوند.
3. **رهگیری در `s6_read_interceptor.py`:**
   * اگر مدل در جریان اجرا ابزار `<read_file>` را برای یکی از فایل‌های وابسته (که جزو فایل‌های هدفِ تغییر در گام فعلی نیست) صدا زد، محتوای کامل فایل که توسط IDE ارسال شده در تاریخچه با `FileContract` جایگزین می‌شود تا کانتکست هرگز با کدهای داخلیِ سرویس‌های جانبی آلوده نشود.

### ۵.۲. لایه ترجمه‌ی معنایی پرامپت (`BilingualPromptTranspilerStage` - Stage 2)
هدف: مدل‌های کدنویس چینی/انگلیسی بالاترین دقت استدلال را روی پرامپت‌های انگلیسی فنی دارند.
1. اگر پیام کاربر حاوی کاراکترهای فارسی باشد، نسخه‌ی اصلی در `ctx.raw_user_prompt` ذخیره می‌شود.
2. آداپتور `LlmPromptTranspilerAdapter` یک درخواست غیر-استریم سریع (`max_tokens=300`, `temperature=0.0`) به `llama-server` می‌فرستد تا متن فارسی را به یک **دستور مهندسی انگلیسی دقیق** ترجمه کند (با قانون حفظ ۱۰۰٪ مسیر فایل‌ها، نام توابع و بلوک‌های کد).
3. این متن انگلیسی هم برای جستجوی دقیق‌تر در RAG (`Stage 7`) و هم به عنوان دستور اصلی در پرامپت نهایی استفاده می‌شود؛ در حالی که در دستورالعمل انتهایی قید می‌شود پاسخ توضیحی به زبان پیام اصلی کاربر (`ctx.raw_user_prompt`) باشد.

### ۵.۳. بودجه‌بندی دقیق توکن و چیدمان کش (`s9_prompt_compiler.py`)
سقف کل کانتکست `12288` توکن (`9216` توکن ورودی + `3072` توکن خروجی) است. شمارش توکن‌ها **منحصراً** از طریق `ITokenizer` (اندپوینت `/tokenize` در `llama-server`) انجام می‌شود تا هیچ خطای تخمینی رخ ندهد.
برای استفاده حداکثری از کشِ سخت‌افزاری VRAM (`--cache-reuse 256`), چیدمان بلوک‌ها **باید کاملاً دترمینستیک** (بدون Timestamp یا UUID متغیر در بلوک‌های اول) و از ثابت‌ترین به متغیرترین باشد:
1. **بلوک ۱ (کاملاً ثابت - ۲۲۰۰ توکن):** قوانین سیستمی و تعریف ابزارهای XML در Roo Code.
2. **بلوک ۲ (نیمه‌ثابت - ۱۸۰۰ توکن):** قراردادهای API جعبه‌سیاه (`Black-Box Contracts`) فایل‌های وابسته از FalkorDB.
3. **بلوک ۳ (نیمه‌پویا - ۱۵۰۰ توکن):** ۳ قطعه‌ی برتر داکیومنت‌های Go/Laravel/React/Inertia از مرحله‌ی Reranker.
4. **بلوک ۴ (پویا - ۸۰۰ توکن):** خلاصه گام‌های انجام‌شده قبلی (`[COMPLETED_EPISODES]`) + دستور گام فعال فعلی (`[ACTIVE_SUBTASK]`).
5. **بلوک ۵ (کاملاً پویا - ۲۹۱۶ توکن):** تاریخچه پاکسازی‌شده‌ی گام فعلی + دستور ترجمه‌شده + هشدار احتمالی `CircuitBreaker`.

### ۵.۴. الگوریتم استریم هوشمند و گارد سینتکس (`ast_stream_guard.py`)
1. توکن‌های متنی و بلوک `<thinking>...</thinking>` به صورت زنده (SSE) به Roo Code استریم می‌شوند.
2. به محض باز شدن تگ `<write_to_file>` یا `<apply_diff>`، ارسال به IDE متوقف شده و کد در `CodeBlockBuffer` جمع می‌شود.
3. پس از بسته شدن تگ، کد با `TreeSitterAdapter.validate_syntax()` بررسی می‌شود؛ در صورت وجود خطای سینتکسی، `MicroRepairService` حداکثر ۱ بار کد و خطای دقیق `tree-sitter` را به مدل می‌فرستد تا اصلاح شود و سپس کد سالم به IDE تحویل داده می‌شود.

### ۵.۵. الگوریتم نگهبان ضد لوپ (`s8_circuit_breaker.py`)
1. انگشت‌نگاری `SHA256(tool_name + target_file + normalized_content_hash)` در Redis ذخیره می‌شود.
2. **تکرار بار دوم (`count == 2`):** تزریق اخطار سیستمی `[SYSTEM INTERVENTION: LOOP DETECTED]` و تغییر پویای `temperature = 0.45` و `repeat_penalty = 1.18`.
3. **تکرار بار سوم (`count >= 3`):** پرتاب `CircuitOpenError`، قطع درخواست GPU و بازگرداندن تگ `<ask_followup_question>` به Roo Code برای دریافت راهنمایی از کاربر.

---

## ۶. مشخصات زیرساخت داکر (`docker-compose.yml` Specification)

شبکه داخلی: `symphonic-net` (Bridge). تمام سرویس‌ها دارای `healthcheck` و محدودیت حافظه (`mem_limit`) هستند:

1. **`llama-server`:**
   * ایمیج: `ghcr.io/ggerganov/llama.cpp:server-cuda`
   * پورت: `8080:8080` | والیوم: `./models:/models:ro`
   * دستور اجرا:
     `-m /models/qwen2.5-coder-7b-instruct-iq4_xs.gguf --host 0.0.0.0 --port 8080 -ngl 99 -c 12288 -np 1 -fa on -ctk q8_0 -ctv q8_0 --cache-reuse 256 --metrics`
   * دسترسی GPU: `deploy.resources.reservations.devices` (`driver: nvidia`, `count: 1`, `capabilities: [gpu]`).
2. **`falkordb` (دیتابیس گرافی قراردادهای کد + ماشین وضعیت Redis):**
   * ایمیج: `falkordb/falkordb:latest` | پورت‌ها: `6379:6379` و `3000:3000` (UI گراف).
3. **`qdrant` (موتور جستجوی وکتوری و هیبریدی داکیومنت‌ها):**
   * ایمیج: `qdrant/qdrant:latest` | پورت: `6333:6333`.
4. **`infinity` (موتور سبک CPU/ONNX برای Embedding و Reranking):**
   * ایمیج: `michaelf34/infinity:latest-cpu` | پورت: `7997:7997`
   * دستور اجرا: `v2 --model-id BAAI/bge-small-en-v1.5 --model-id BAAI/bge-reranker-base --port 7997 --device cpu` *(به دلیل وجود Stage 2 مترجم انگلیسی، از مدل فوق‌سبک ۱۳۰ مگابایتی انگلیسی استفاده می‌شود که مصرف RAM را به حداقل می‌رساند).*
5. **`phoenix` (داشبورد تلمتری و رصد پرامپت‌ها):**
   * ایمیج: `arizeai/phoenix:latest` | پورت‌ها: `6006:6006` (UI) و `4317:4317` (OTLP).
6. **`orchestrator` (مغز متفکر FastAPI):**
   * بیلد از `./orchestrator/Dockerfile` | پورت: `8000:8000`
   * والیوم‌ها: `./orchestrator/src:/app/src`, `./docs_corpus:/app/docs_corpus:ro`, `${HOST_PROJECTS_DIR}:/workspace:ro`.

---

## ۷. نقشه راه اجرایی ۱۲ فازی (گام‌به‌گام برای Antigravity)

> **قانون اجرا برای ایجنت (Antigravity):** هرگز دو فاز را با هم اجرا نکن! در هر نوبت فقط فاز خواسته شده را کدنویسی کن، تست‌های آن فاز را اجرا کن و منتظر تایید کاربر بمان.

### فاز ۱: زیرساخت کانتینری، تنظیمات GPU و اسکریپت بررسی سلامت (`Infrastructure & Health`)
* **هدف:** ساخت `docker-compose.yml`، `.env.example`، ساختار پوشه‌ها و بالا آوردن سرویس‌های زیرساختی.
* **فایل‌های خروجی:** `docker-compose.yml`, `.env.example`, `orchestrator/Dockerfile`, `orchestrator/pyproject.toml`, `scripts/verify_phase.py`.
* **معیار پذیرش (Test Gate):** اجرای کانتینرها و تایید اینکه `llama-server` مدل را زیر ۵.۰ گیگابایت VRAM لود می‌کند و هر ۶ سرویس پاسخ سالم می‌دهند.

### فاز ۲: هسته دامنه (`Domain Layer`) و قراردادهای پورت (`Ports Layer`)
* **هدف:** پیاده‌سازی کامل لایه‌ی ۱ و ۲ معماری هگزاگونال بدون هیچ وابستگی خارجی (شامل موجودیت `FileContract` و پورت‌های `ITokenizer` و `IPromptTranspiler`).
* **فایل‌های خروجی:** تمام فایل‌های داخل `src/domain/` و `src/ports/`.
* **معیار پذیرش (Test Gate):** پاس شدن تست‌های واحد (`pytest tests/domain`) و تایید `mypy --strict`.

### فاز ۳: آداپتورهای موتور استنتاج (`LlamaCppAdapter` + `Tokenizer` + `PromptTranspiler`) و درگاه OpenAI
* **هدف:** اتصال لایه‌ی Presentation به `llama-server`، شمارش دقیق توکن از اندپوینت `/tokenize` و پیاده‌سازی مترجم سریع پرامپت فارسی به انگلیسی.
* **فایل‌های خروجی:** `src/adapters/llm/llama_cpp_adapter.py`, `src/adapters/llm/llm_prompt_transpiler.py`, `src/presentation/api/v1_openai_router.py`, `src/presentation/schemas/openai_DTOs.py`, `src/config/settings.py`, `src/config/container.py`, `src/main.py`.
* **معیار پذیرش (Test Gate):** ارسال یک پرامپت فارسی با `curl` به `http://localhost:8000/v1/chat/completions` و تایید ترجمه شدن پرامپت به انگلیسی فنی و دریافت استریم پاسخ.

### فاز ۴: داشبورد مانیتورینگ دوگانه (`Cockpit Live HUD` + `Arize Phoenix Adapter`)
* **هدف:** ساخت داشبورد گرافیکی زنده قبل از نوشتن مراحل پیچیده‌ی پایپ‌لاین.
* **فایل‌های خروجی:** `src/adapters/telemetry/phoenix_otel_adapter.py`, `src/adapters/telemetry/websocket_hud_broadcaster.py`, `src/presentation/hud/hud_router.py`, `src/presentation/hud/templates/index.html`.
* **جزئیات رابط گرافیکی (`/hud`):** صفحه Dark Mode با Tailwind CSS و Alpine.js نمایش‌دهنده‌ی:
  1. نوار بودجه‌بندی دقیق توکن هر بلوک (System, Black-Box Contracts, RAG, History).
  2. نمایش پرامپت اصلی فارسی در کنار نسخه‌ی ترجمه‌شده‌ی انگلیسی (`Transpiled Spec`).
  3. مرحله‌ی فعال پایپ‌لاین (Stage 1 تا Stage 9) و درخت گام‌های DAG.
  4. وضعیت `Circuit Breaker`, `DependencyReadInterceptor` و `AST Syntax Guard`.
* **معیار پذیرش (Test Gate):** باز کردن `http://localhost:8000/hud` و `http://localhost:6006` و مشاهده‌ی زنده متریک‌های یک درخواست تستی.

### فاز ۵: پایپ‌لاین پایه و مراحل ۱ تا ۳ (`Sanitizer`, `Prompt Transpiler`, `Intent Router`)
* **هدف:** پیاده‌سازی الگوی Chain of Responsibility و سه مرحله‌ی اول پالایش و ترجمه‌ی ورودی.
* **فایل‌های خروجی:** `src/application/context/pipeline_context.py`, `src/application/stages/s1_history_sanitizer.py`, `src/application/stages/s2_prompt_transpiler.py`, `src/application/stages/s3_intent_router.py`.
* **معیار پذیرش (Test Gate):** ارسال تاریخچه شلوغ + سوال فارسی و مشاهده‌ی فشرده‌سازی تاریخچه و ترجمه‌ی فنی در `/hud`.

### فاز ۶: موتور استخراج قراردادهای جعبه‌سیاه (`TreeSitterAdapter` + `FalkorDBGraphAdapter`)
* **هدف:** پیاده‌سازی پارسر `tree-sitter >= 0.23` برای تولید `FileContract` (حذف کامل بدنه‌ی توابع و حفظ Docblock + Signature) و ذخیره‌ی گراف وابستگی در FalkorDB.
* **فایل‌های خروجی:** `src/adapters/parser/treesitter_adapter.py`, `src/adapters/graph_and_state/falkordb_graph_adapter.py`, `src/application/services/workspace_indexer_service.py`.
* **معیار پذیرش (Test Gate):** ایندکس کردن یک پروژه‌ی نمونه Go یا Laravel و تایید اینکه خروجی `FileContract` برای فایل‌ها مطلقاً هیچ بدنه تابعی ندارد و صرفاً شبیه یک API Stub تمیز است.

### فاز ۷: مراحل ۵ و ۶ پایپ‌لاین (`BlackBoxContractHarvester` + `DependencyReadInterceptor`)
* **هدف:** تزریق خودکار قرارداد جعبه‌سیاه فایل‌های وابسته به فایل فعلی و مسدود کردن خواندن بدنه فایل‌های غیرهدف توسط ابزار `<read_file>`.
* **فایل‌های خروجی:** `src/application/stages/s5_contract_harvester.py`, `src/application/stages/s6_read_interceptor.py`.
* **معیار پذیرش (Test Gate):** شبیه‌سازی درخواست ویرایش فایل `A` که به `B` وابسته است؛ تایید تزریق قرارداد `B` و رهگیری تلاش مدل برای خواندن کامل `B`.

### فاز ۸: پایپ‌لاین دانش دو مرحله‌ای (`Qdrant` + `Infinity` + `HybridRagRetrievalStage`)
* **هدف:** ایندکس کردن داکیومنت‌های Go، Laravel، React و Inertia بدون شکستن بلوک‌های کد و بازیابی دو مرحله‌ای (Hybrid + Rerank) بر اساس کوئری ترجمه‌شده‌ی انگلیسی.
* **فایل‌های خروجی:** `src/adapters/vector/qdrant_adapter.py`, `src/adapters/embedding/infinity_adapter.py`, `src/adapters/parser/markdown_chunker.py`, `src/application/services/doc_ingestion_service.py`, `src/application/stages/s7_hybrid_rag_retriever.py`, `scripts/ingest_docs.py`.
* **معیار پذیرش (Test Gate):** اجرای `ingest_docs.py` و دریافت ۳ قطعه داکیومنت مرتبط با امتیاز Rerank بالای `0.75`.

### فاز ۹: ماشین وضعیت ضد آلزایمر و خردکن تسک (`DagTaskPlannerStage` + `RedisStateAdapter`)
* **هدف:** شکستن تسک‌های پیچیده به گام‌های اتمی در Redis/FalkorDB و فشرده‌سازی گام‌های تکمیل‌شده (Episodic Memory Folding).
* **فایل‌های خروجی:** `src/adapters/graph_and_state/redis_state_adapter.py`, `src/application/stages/s4_dag_planner.py`.
* **معیار پذیرش (Test Gate):** ارسال یک تسک چندمرحله‌ای و تایید فولد شدن تاریخچه‌ی گام ۱ پس از اتمام آن.

### فاز ۱۰: نگهبان ضد لوپ (`CircuitBreakerGuardStage`) و کامپایلر کانتکست (`KvAlignedPromptCompiler`)
* **هدف:** پیاده‌سازی مراحل ۸ و ۹ پایپ‌لاین برای شکستن لوپ‌های تکرار و چیدمان دترمینستیک بلوک‌ها برای کش VRAM با شمارش دقیق توکن.
* **فایل‌های خروجی:** `src/application/stages/s8_circuit_breaker.py`, `src/application/stages/s9_prompt_compiler.py`.
* **معیار پذیرش (Test Gate):** شبیه‌سازی ۳ خطای تکراری و تایید فعال‌سازی `CircuitOpenError`، و تایید ثابت ماندن بایت‌به‌بایت بلوک ۱ و ۲ در درخواست‌های متوالی.

### فاز ۱۱: بافر استریم هوشمند و گارد سینتکس خروجی (`HybridAstStreamGuard` & `MicroRepair`)
* **هدف:** رهگیری تگ‌های `<write_to_file>` و `<apply_diff>` در استریم، اعتبارسنجی سینتکس با `tree-sitter` قبل از تحویل به IDE و تعمیر خودکار خطاها.
* **فایل‌های خروجی:** `src/application/stream/xml_tag_detector.py`, `src/application/stream/ast_stream_guard.py`, `src/application/stream/micro_repair_service.py`.
* **معیار پذیرش (Test Gate):** شبیه‌سازی خروجی کد خراب Go/PHP و تایید اصلاح خودکار آن در پشت صحنه قبل از ارسال به IDE.

### فاز ۱۲: تست یکپارچه‌سازی نهایی (End-to-End) و اتصال به Roo Code و Continue
* **هدف:** اتصال واقعی VS Code به ارکستریتور و اجرای یک سناریوی کامل کدنویسی.
* **فایل‌های خروجی:** `src/presentation/api/admin_router.py`, راهنمای تنظیمات `roo_code_settings.json` و `continue_config.json`.
* **معیار پذیرش نهایی:** اجرای یک تسک واقعی در Roo Code با نظارت زنده روی `/hud` و تایید کش شدن پرامپت در `llama-server`.