# 📋 Symphonic Orchestrator - وضعیت پیشرفت و سند انتقال نشست (Session Handover)

> **توجه برای ایجنت جدید / ادامه کار:** این سند وضعیت دقیق و به‌روز پروژه است. سند مرجع اصلی و تغییرناپذیر سیستم `ARCHITECTURE.md` است که نباید تغییر داده شود.

---

## ۱. وضعیت کلی فازها

| فاز | عنوان | وضعیت | خلاصه خروجی و نتیجه Test Gate |
| :--- | :--- | :---: | :--- |
| **فاز ۱** | **زیرساخت و سلامت (`Infrastructure & Health`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۶ کانتینر Healthy، VRAM روی `4.55 GiB / 5.10 GB`، مدل `BAAI/bge-small-en-v1.5` تاییدشده در `/models` (`verify_phase.py --phase 1`). |
| **فاز ۲** | **لایه هسته و پورت‌ها (`Domain & Ports`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۱۸ فایل Domain/Ports + ۲۷ تست واحد و گارد معماری AST/SRP، `mypy --strict` بدون خطا (`verify_phase.py --phase 2`). |
| **فاز ۳** | **آداپتورهای LLM، توکنایزر، مترجم و درگاه OpenAI** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۷ فایل سورس + تست‌های فاز ۳ (`32 passed`)، `mypy --strict` بدون خطا در ۳۸ فایل + تست زنده استریم SSE فارسی روی RTX 3050 (`verify_phase.py --phase 3`). |
| **فاز ۴** | **داشبورد مانیتورینگ دوگانه (`Cockpit Live HUD` + `Phoenix`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `phoenix_otel_adapter.py`، `websocket_hud_broadcaster.py`، `hud_router.py`، `index.html` (Dark Mode)، پورت `IHudBroadcaster`، هندلینگ ۵۰۳ و Fallback ترجمه، ۴۱ تست پاس شده (`verify_phase.py --phase 4`). |
| **فاز ۵** | **پایپ‌لاین پایه و مراحل ۱ تا ۳ (`Sanitizer`, `Transpiler`, `Intent Router`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `pipeline_context.py`, `s1_history_sanitizer.py`, `s2_prompt_transpiler.py`, `s3_intent_router.py`, `test_phase5_pipeline.py`، تایید E2E چیدمان مراحل S1 تا S3 (`verify_phase.py --phase 5`). |
| **فاز ۶** | **استخراج قراردادهای جعبه‌سیاه و گراف (`TreeSitter` + `FalkorDB`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `treesitter_adapter.py` (Go/PHP/TS)، اکسترکتورهای تخصصی، `falkordb_graph_adapter.py`، `workspace_indexer_service.py`، استاب‌سازی کامل بدنه با `{ /* implementation hidden */ }` (`verify_phase.py --phase 6`). |
| **فاز ۷** | **مراحل ۵ و ۶ پایپ‌لاین (`ContractHarvester` + `ReadInterceptor`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `s5_contract_harvester.py` (استخراج ۱-Hop از گراف)، `s6_read_interceptor.py` (مسدودسازی خواندن فایل وابسته و تزریق استاب)، نرمال‌سازی مسیرها (`verify_phase.py --phase 7`). |
| **فاز ۸** | **پایپ‌لاین دانش دو مرحله‌ای (`Qdrant` + `Infinity` + `HybridRagRetrieval`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `markdown_chunker.py` (حفظ بلوک‌های کد)، `qdrant_adapter.py`، `infinity_adapter.py` (CPU Embed/Rerank)، `doc_ingestion_service.py`، `s7_hybrid_rag_retriever.py`، `ingest_docs.py`، ۸ تست جدید (`verify_phase.py --phase 8`). |
| **فاز ۹** | **ماشین وضعیت ضد آلزایمر و خردکن تسک (`DagTaskPlannerStage` + `RedisStateAdapter`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `redis_state_adapter.py` (پروتکل Redis در FalkorDB با فال‌بک In-Memory)، `s4_dag_planner.py` (خردکردن تسک به گام‌های DAG و فشرده‌سازی اپیزودیک تاریخچه)، ۶ تست پاس‌شده (`verify_phase.py --phase 9`). |
| **فاز ۱۰** | **نگهبان ضد لوپ (`CircuitBreakerGuardStage`) و کامپایلر کانتکست (`KvAlignedPromptCompiler`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `s8_circuit_breaker.py` (انگشت‌نگاری اکشن و شکستن لوپ)، `s9_prompt_compiler.py` (چیدمان ۵ بلوک دترمینستیک KV-Cache و بودجه‌بندی توکن)، ۳ تست جدید (`verify_phase.py --phase 10`). |
| **فاز ۱۱** | **بافر استریم هوشمند و گارد سینتکس خروجی (`HybridAstStreamGuard` & `MicroRepair`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `xml_tag_detector.py` (ماشین وضعیت استریم تگ‌ها)، `micro_repair_service.py` (اصلاح خودکار خطای سینتکس با LLM)، `ast_stream_guard.py` (بافر کردن کد و تست سینتکس Tree-sitter)، ۳ تست جدید (`verify_phase.py --phase 11`). |
| **فاز ۱۲** | **تست یکپارچه‌سازی نهایی (End-to-End) و اتصال به Roo Code و Continue** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | تست کامل E2E پایپ‌لاین ۹ مرحله‌ای، Circuit Breaker، اندپوینت‌های `/admin/*` و فایل‌های کانفیگ Roo Code & Continue (`verify_phase.py --phase 12`). |

---

## ۲. مشخصات پروژه و محیط اجرا
* **مخزن گیت‌هاب:** [https://github.com/soroushg78/local-agent](https://github.com/soroushg78/local-agent) (شاخه `main`)
* **معماری:** هگزاگونال (Ports & Adapters) + اصل تک‌مسئولیتی سخت‌گیرانه (SRP ≤ ۲۰۰ خط در هر فایل).
* **سخت‌افزار:** `NVIDIA GeForce RTX 3050 6GB Laptop GPU` (سقف مجاز VRAM در WSL2: **5.10 GB**).
* **محیط دوگانه (Dual Environment):**
  * **ویندوز (`C:\python`):** ویرایش، کدنویسی، اجرای تست‌های محلی و سرور.
  * **لینوکس WSL2 (`/home/soroush/python` روی Ubuntu-22.04):** فایل‌سیستم بومی `ext4` برای اجرای داکر و دسترسی مستقیم GPU.

---

## ۳. خلاصه دستاوردهای تاییدشده

### الف) فازهای ۱ تا ۴ — زیرساخت، دامنه، LLM و داشبورد مانیتورینگ HUD
* زیرساخت داکر ۶ کانتینره، لایه Domain/Ports با صفر وابستگی خارجی، آداپتور Llama.cpp با استریم SSE فارسی، داشبورد مانیتورینگ Cockpit HUD با WebSocket و تلمتری OTel فینیکس کاملاً عملیاتی هستند.

### ب) فاز ۵ — پایپ‌لاین پایه و مراحل ۱ تا ۳ (`verify_phase.py --phase 5`)
* **`src/application/context/pipeline_context.py` (۱۵۹ خط):** شیء حامل وضعیت در طول اجرای درخواست شامل سشن، پیام‌ها، نیت، استک‌های فعال و قراردادها.
* **`src/application/stages/s1_history_sanitizer.py` (۱۴۶ خط):** پاکسازی محتوای فایل‌های خوانده‌شده قدیمی بالای ۴۰ خط و خلاصه‌سازی Stack Traceهای طولانی بالای ۱۵ خط با حفظ پرامپت فعال کاربر.
* **`src/application/stages/s2_prompt_transpiler.py` (۵۷ خط):** ترجمه پرامپت فارسی کاربر به دستور مهندسی انگلیسی با دمای ۰.۰ و حفظ نام توابع و مسیر فایل‌ها.
* **`src/application/stages/s3_intent_router.py` (۱۵۶ خط):** تشخیص نیت (`DIRECT_EDIT`, `COMPLEX_DAG`, `TOOL_FEEDBACK`, `CHAT_QUERY`) و تشخیص استک‌های فعال (Go, PHP, React, TSX, Inertia).
* **تست گیت فاز ۵:** پاس شدن تمام ۵ تست در `test_phase5_pipeline.py` و تایید اجرای متوالی مراحل S1 تا S3.

### ج) فاز ۶ — استخراج قراردادهای جعبه‌سیاه و گراف وابستگی (`verify_phase.py --phase 6`)
* **`src/adapters/parser/treesitter_adapter.py` و اکسترکتورهای تخصصی (`ast_utils.py`, `go_extractor.py`, `php_extractor.py`, `ts_extractor.py`):** استخراج AST با `tree-sitter >= 0.23` برای زبان‌های Go، PHP و TypeScript/TSX با حفظ Docblockها و امضای توابع و جایگزینی کامل بدنه توابع با `{ /* implementation hidden */ }`.
* **`src/adapters/graph_and_state/falkordb_graph_adapter.py` (۱۶۱ خط) به همراه فال‌بک InMemory:** ذخیره گراف وابستگی‌ها و کوئری‌گیری همسایه‌های ۱-Hop با Cypher.
* **`src/application/services/workspace_indexer_service.py` (۱۴۹ خط):** سرویس پیمایش بازگشتی ورک‌اسپیس با فیلترهای استثنا (`node_modules`, `vendor`, `.git`).
* **تست گیت فاز ۶:** پاس شدن ۱۳ تست تخصصی در `test_phase6_parser.py` و `test_phase6_graph.py`.

### د) فاز ۷ — مراحل ۵ و ۶ پایپ‌لاین (`verify_phase.py --phase 7`)
* **`src/application/stages/s5_contract_harvester.py` (۱۲۵ خط):** استخراج خودکار قراردادهای ۱-Hop فایل‌های وابسته از گراف و تزریق آن‌ها به بلوک قراردادهای کانتکست با نرمال‌سازی مسیرها.
* **`src/application/stages/s6_read_interceptor.py` (۱۷۰ خط):** رهگیری فراخوانی‌های ابزار `<read_file>` برای فایل‌های وابسته و جایگزینی محتوای فایل با استاب قرارداد جعبه‌سیاه (`// [INTERCEPTED DEPENDENCY READ - IMPLEMENTATION HIDDEN]`).
* **تست گیت فاز ۷:** پاس شدن ۷ تست یکپارچگی در `test_phase7_stages.py` و تایید زنجیره کامل مراحل S1 -> S2 -> S3 -> S5 -> S6.

### ه) فاز ۸ — پایپ‌لاین دانش دو مرحله‌ای (`verify_phase.py --phase 8`)
* **`src/adapters/parser/markdown_chunker.py` (۱۳۱ خط):** پارسر هوشمند فایل‌های Markdown با حفظ یکپارچگی بلوک‌های کد Fenced (` ``` `) و استخراج سلسله‌مراتب تیترها.
* **`src/adapters/vector/qdrant_adapter.py` (۱۸۹ خط):** پیاده‌سازی کامل `IVectorStore` برای ذخیره و جستجوی برداری داکیومنت‌ها (۳۸۴ بُعدی) با فیلتر استک در Payload و فال‌بک مقاوم In-Memory.
* **`src/adapters/embedding/infinity_adapter.py` (۱۳۰ خط):** پیاده‌سازی همزمان `IEmbeddingProvider` و `IRerankerProvider` برای تعامل با سرور Infinity CPU به همراه شبیه‌سازی ریرنکر مبتنی بر Overlap و کسینوسی در حالت آفلاین.
* **`src/application/services/doc_ingestion_service.py` (۷۳ خط):** سرویس پیمایش و ایندکس مستندات پوشه `docs_corpus/` برای فریم‌ورک‌های Go، Laravel، React و Inertia.
* **`src/application/stages/s7_hybrid_rag_retriever.py` (۸۸ خط):** مرحله هفتم پایپ‌لاین با استخراج ۱۵ کاندیدا از وکتور استور، ریرنک کردن تا ۳ چانک برتر و فیلتر بر اساس آستانه اطمینان `min_score >= 0.75` و ارسال ایونت تلمتری.
* **`scripts/ingest_docs.py` (۸۵ خط):** اسکریپت خط فرمان مستقل برای پردازش کل داکیومنت‌ها و تست بازیابی دو مرحله‌ای.
* **تست گیت فاز ۸:** پاس شدن ۸ تست در `test_phase8_vector_and_embedding.py` و `test_phase8_rag.py`.

### و) فاز ۹ — ماشین وضعیت ضد آلزایمر و خردکن تسک (`verify_phase.py --phase 9`)
* **`src/adapters/graph_and_state/redis_state_adapter.py` (۱۶۲ خط):** پیاده‌سازی کامل `IStateStore` روی پروتکل Redis در FalkorDB برای ذخیره اتمیک شمارنده‌های تکرار اکشن و نگهداری TaskPlan به صورت سریالایز JSON با حالت فال‌بک In-Memory.
* **`src/application/stages/s4_dag_planner.py` (۱۲۶ خط):** مرحله چهارم پایپ‌لاین؛ شکستن اهداف چندمرحله‌ای کاربر به DAG گام‌های اتمی (`SubTask`) با تعیین وابستگی‌ها (`depends_on`) و فشرده‌سازی اپیزودیک تاریخچه (`Episodic Memory Folding`) هنگام اتمام هر گام.
* **تست گیت فاز ۹:** پاس شدن ۶ تست در `test_phase9_redis_state.py` و `test_phase9_dag_planner.py` و تایید E2E فولد شدن تاریخچه گام ۱ پس از اتمام آن.

### ز) فاز ۱۰ — نگهبان ضد لوپ و کامپایلر کانتکست (`verify_phase.py --phase 10`)
* **`src/application/stages/s8_circuit_breaker.py` (۱۲۴ خط):** مرحله هشتم پایپ‌لاین؛ محاسبه انگشت‌نگاری اتمیک اکشن‌ها، تغییر پویای دما به `0.45` و جریمه تکرار به `1.18` در تکرار دوم، و پرتاب خطای `CircuitOpenError` در تکرار سوم برای شکستن قطعی لوپ.
* **`src/application/stages/s9_prompt_compiler.py` (۱۲۵ خط):** مرحله نهم پایپ‌لاین؛ چیدمان دقیق دترمینستیک ۵ بلوک پرامپت (سیستم، قراردادها، داکیومنت‌ها، پلن اپیزودیک، تاریخچه) از ثابت‌ترین به متغیرترین جهت حداکثر کردن استفاده از KV Cache سخت‌افزاری VRAM با تضمین انطباق بایت‌به‌بایت بلوک ۱ و ۲.
* **تست گیت فاز ۱۰:** پاس شدن ۳ تست در `test_phase10_circuit_breaker_and_compiler.py` و تایید E2E رفتار Circuit Breaker و دترمینیسم بایت‌به‌بایت بلوک‌ها.

### ح) فاز ۱۱ — بافر استریم هوشمند و گارد سینتکس خروجی (`verify_phase.py --phase 11`)
* **`src/application/stream/xml_tag_detector.py` (۱۱۴ خط):** ماشین وضعیت استریم که توکن‌های متنی و تگ `<thinking>` را زنده عبور داده و با رسیدن به `<write_to_file>` یا `<apply_diff>` وارد حالت بافر می‌شود.
* **`src/application/stream/micro_repair_service.py` (۷۹ خط):** سرویس ترمیم سریع کد؛ در صورت گزارش خطای سینتکسی توسط Tree-sitter، با ۱ فراخوانی سریع بدون پرامپت حاشیه‌ای، کد را تعمیر می‌کند.
* **`src/application/stream/ast_stream_guard.py` (۱۰۱ خط):** اینترسپتور خروجی استریم LLM؛ بافر کردن کد، اعتبارسنجی سینتکس با Tree-sitter و تحویل تضمین‌شده‌ی کد سالم به IDE.
* **تست گیت فاز ۱۱:** پاس شدن ۳ تست در `test_phase11_stream_guard.py` و تایید E2E رهگیری کد خراب Go در استریم و تعمیر خودکار آن در پشت صحنه قبل از ارسال به کلاینت.

### خ) فاز ۱۲ — یکپارچه‌سازی نهایی (End-to-End)، اندپوینت‌های مدیریتی و پیکربندی IDEها (`verify_phase.py --phase 12`)
* **`src/presentation/api/admin_router.py` (۱۴۲ خط):** اندپوینت‌های مدیریتی `/admin/index-workspace` (ایندکس قراردادهای جعبه‌سیاه)، `/admin/ingest-docs` (تزریق داکیومنت‌های مارک‌داون به Qdrant) و `/admin/clear-cache` (پاکسازی وضعیت نشست در Redis).
* **`src/presentation/api/sse_stream_builder.py` (۱۲۹ خط):** سازنده استریم SSE برای OpenAI، اینترسپشن امن کدهای استریمی از طریق `HybridAstStreamGuard` و مداخله لوپ Circuit Breaker با تگ `<ask_followup_question>`.
* **`src/config/pipeline_factory.py` (۵۰ خط):** کارخانه تولید پایپ‌لاین کامل ۹ مرحله‌ای بر اساس استانداردهای Chain-of-Responsibility.
* **`src/presentation/api/v1_openai_router.py` (۱۶۱ خط):** ارتقای درگاه OpenAI با اجرای متوالی مراحل ۱ تا ۹ پایپ‌لاین روی هر درخواست و عبور استریم خروجی از گارد AST.
* **پیکربندی کلاینت‌های هوش مصنوعی (IDE Configurations):**
  - **`roo_code_settings.json`:** تنظیمات استاندارد و اتصال Roo Code به اندپوینت `:8000/v1` با مدل `symphonic-qwen2.5-coder-7b` و کانتکست ۱۲۲۸۸ توکن.
  - **`continue_config.json`:** پیکربندی افزونه Continue.dev برای مدل اصلی چت، تکمیل کد تب (Tab Autocomplete) و دستورات سفارشی مدیریتی.
* **تست گیت فاز ۱۲:** پاس شدن ۴ تست یکپارچگی در `test_phase12_admin_and_ide.py` و `test_phase12_e2e_pipeline.py`، اعتبارسنجی اندپوینت‌های ادمین، اجرای E2E پایپ‌لاین و قطع لوپ توسط Circuit Breaker.

---

## ۴. نتایج ممیزی و کیفیت کد
* **مجموع تست‌های پاس‌شده:** **۹۲ از ۹۲ تست پاس‌شده (۱۰۰٪)** در `verify_phase.py --phase 12`.
* **بررسی تایپ استاتیک (`mypy --strict`):** **صفر خطا در تمامی فایل‌های سورس پروژه**.
* **قانون تک‌مسئولیتی سخت‌گیرانه (Strict SRP):** تمام فایل‌های پروژه زیر ۲۰۰ خط کد هستند.
* **خلوص معماری هگزاگونال:** صفر ایمپورت زیرساختی در لایه‌های دامنه، پورت و اپلیکیشن.

---

## ۵. وضعیت نهایی پروژه — تکمیل ۱۰۰٪ تمامی ۱۲ فاز معماری (`Project Fully Delivered`)

پروژه **Symphonic Local Agentic Orchestrator** مطابق با تمامی مفاد سند معماری `ARCHITECTURE.md` به صورت کامل، ماژولار، با رعایت دقیق مرزهای معماری هگزاگونال و بودجه‌بندی سخت‌گیرانه سخت‌افزاری پیاده‌سازی و اعتبارسنجی شد.

| فاز | عنوان فاز | وضعیت | تاییدیه گیت |
|:---:|:---|:---:|:---:|
| ۱ | زیرساخت کانتینری و بررسی سلامت منابع | ✅ تکمیل | `verify_phase.py --phase 1` |
| ۲ | لایه دامنه و قراردادهای پورت هگزاگونال | ✅ تکمیل | `verify_phase.py --phase 2` |
| ۳ | آداپتورهای موتور استنتاج LLaMA و درگاه OpenAI | ✅ تکمیل | `verify_phase.py --phase 3` |
| ۴ | داشبورد مانیتورینگ زنده Live HUD و تلمتری Phoenix | ✅ تکمیل | `verify_phase.py --phase 4` |
| ۵ | پایپ‌لاین پایه و مراحل ۱ تا ۳ (Sanitizer, Transpiler, Router) | ✅ تکمیل | `verify_phase.py --phase 5` |
| ۶ | موتور استخراج قراردادهای جعبه‌سیاه (Tree-sitter + FalkorDB) | ✅ تکمیل | `verify_phase.py --phase 6` |
| ۷ | مراحل ۵ و ۶ پایپ‌لاین (Contract Harvester & Read Interceptor) | ✅ تکمیل | `verify_phase.py --phase 7` |
| ۸ | پایپ‌لاین دانش دو مرحله‌ای RAG (Qdrant + Infinity + Chunker) | ✅ تکمیل | `verify_phase.py --phase 8` |
| ۹ | ماشین وضعیت ضد آلزایمر و خردکن تسک (DAG Planner + Redis) | ✅ تکمیل | `verify_phase.py --phase 9` |
| ۱۰ | نگهبان ضد لوپ (Circuit Breaker) و کامپایلر کانتکست KV | ✅ تکمیل | `verify_phase.py --phase 10` |
| ۱۱ | بافر استریم هوشمند و گارد سینتکس خروجی (Stream Guard & Repair) | ✅ تکمیل | `verify_phase.py --phase 11` |
| ۱۲ | تست یکپارچگی End-to-End، اندپوینت‌های ادمین و کانفیگ IDEها | ✅ تکمیل | `verify_phase.py --phase 12` |


| ۱۲ | یکپارچه‌سازی نهایی E2E و پیکربندی IDEها (`Roo Code` & `Continue`) | ✅ تکمیل | `verify_phase.py --phase 12` |

---

## ۶. توسعه‌های پس از فاز ۱۲ (Post-Phase 12 Enhancements)

* **پایگاه دانش جامع RAG (`docs_corpus/` + `DOCS_CATALOG.md`):**
  * گسترش مخزن مستندات رسمی به **۲۸ دسته‌بندی**، **۴,۳۰۷ فایل Markdown** (`916,852` خط) و **۳۲,۶۶۵ چانک** ایندکس‌شده در Qdrant (`symphonic_docs`) با ایندکس افزایشی (Incremental):
    * **Backend / Frontend:** PHP 8.4 + Laravel 12، Go، JavaScript/TypeScript + React 19 + Inertia v2 + Tailwind CSS.
    * **Python / AI / Data:** Core Python، FastAPI، Pydantic v2، HTTPX، Polars، Pandas، PyTorch، NumPy، Plotly، Seaborn، Scikit-learn، SQLAlchemy 2.0، Data Stack (DuckDB/PyArrow/Qdrant/Redis/FalkorDB).
    * **Databases:** MongoDB، PostgreSQL، MySQL/MariaDB، SQLite.
    * **DevOps & Infra:** Docker & Docker Compose، Nginx، Apache HTTP Server، Linux & GNU Bash.
  * راهنمای تک‌فایل **`DOCS_CATALOG.md`** برای آشنایی سریع ایجنت‌ها و توسعه‌دهندگان با ساختار کل مستندات بدون نیاز به اسکن هزاران فایل.
* **لاگ‌گیری کامل به ازای هر پرامپت (`logs/` + `PromptTraceLogger`):**
  * ثبت خودکار یک فایل Markdown اختصاصی در پوشه `logs/` (مانت‌شده به `/app/logs` در داکر) برای هر درخواست به `/v1/chat/completions`.
  * ثبت ورودی خام کاربر، خروجی ترجمه دوزبانه، وضعیت و زمان اجرای تک‌تک مراحل پایپ‌لاین (S1 تا S9)، چانک‌های بازیابی‌شده از Qdrant (مسیر، استک و امتیاز)، پرامپت نهایی اسمبل‌شده، فکرهای مدل (`<think>` و `reasoning_content`) در حالت استریم و غیراستریم و خروجی نهایی (`test_prompt_trace_logger.py`).
* **سازگاری کامل Stage 9 با ابزارهای Roo Code (`s9_prompt_compiler.py`):**
  * حفظ خودکار پیام `system` و اسکیماهای ابزار XML ارسالی از IDE (مانند `<read_file>`، `<write_to_file>`، `<attempt_completion>` و `<ask_followup_question>`) در بلوک ۱ پرامپت، همراه با کاهش هوشمند تعداد قطعات RAG در صورت نزدیک شدن به سقف `TokenBudget` (`test_prompt_compiler_preserves_incoming_ide_system_tools`).
