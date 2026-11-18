# 📋 Symphonic Orchestrator - وضعیت پیشرفت و سند انتقال نشست (Session Handover)

> **توجه برای ایجنت جدید / ادامه کار:** این سند وضعیت دقیق و به‌روز پروژه است. سند مرجع اصلی و تغییرناپذیر سیستم `ARCHITECTURE.md` است که نباید تغییر داده شود.

---

## ۱. وضعیت کلی فازها

| فاز | عنوان | وضعیت | خلاصه خروجی و نتیجه Test Gate |
| :--- | :--- | :---: | :--- |
| **فاز ۱** | **زیرساخت و سلامت (`Infrastructure & Health`)** | **تکمیل و تایید سخت‌گیرانه (۱۰۰٪)** ✅ | ۶ کانتینر Healthy، VRAM روی `4.55 GiB / 5.10 GB`، مدل `BAAI/bge-small-en-v1.5` تاییدشده در `/models` (`verify_phase.py --phase 1`). |
| **فاز ۲** | **لایه هسته و پورت‌ها (`Domain & Ports`)** | **تکمیل و تایید کامل (۱۰۰٪)** ✅ | ۱۸ فایل Domain/Ports + ۳ سوئیت تست (`23 passed in 0.12s`)، `mypy --strict` بدون خطا در ۲۵ فایل سورس و ۵ فایل تست (`verify_phase.py --phase 2`). |
| **فاز ۳** | **آداپتورهای LLM، توکنایزر، مترجم و درگاه OpenAI** | **آماده شروع** 🚀 | اتصال واقعی به `llama-server`، اندپوینت `/v1/chat/completions`، `settings.py` و `container.py`. |

---

## ۲. مشخصات پروژه و محیط اجرا
* **مخزن گیت‌هاب:** [https://github.com/soroushg78/local-agent](https://github.com/soroushg78/local-agent) (شاخه `main`)
* **معماری:** هگزاگونال (Ports & Adapters) + اصل تک‌مسئولیتی سخت‌گیرانه (SRP ≤ ۲۰۰ خط در هر فایل).
* **سخت‌افزار:** `NVIDIA GeForce RTX 3050 6GB Laptop GPU` (سقف مجاز VRAM در WSL2: **5.10 GB**).
* **محیط دوگانه (Dual Environment):**
  * **ویندوز (`C:\python`):** ویرایش و کدنویسی.
  * **لینوکس WSL2 (`/home/soroush/python` روی Ubuntu-22.04):** فایل‌سیستم بومی `ext4` برای اجرای داکر و دسترسی مستقیم GPU.

---

## ۳. خلاصه دستاوردهای تاییدشده

### الف) فاز ۱ — زیرساخت و سلامت (`python3 scripts/verify_phase.py --phase 1`)
* **مدل مستقر:** `qwen2.5-coder-7b-instruct-q4_k_m.gguf` (`4.68 GB` دیسک = `4.36 GiB` مبنای ۲ + کش `q8_0` با `-c 8192` ← مصرف واقعی **`4.55 GiB` / `4659 MiB`**).
* **۶ سرویس داکر (همگی Healthy با وابستگی سخت‌گیرانه `service_healthy`):**
  * `symphonic-llama-server` (`:8080`) — HTTP 200 OK (`4.1ms`)
  * `symphonic-falkordb` (`:6379`, `:3000`) — Redis PONG OK (`0.6ms`)
  * `symphonic-qdrant` (`:6333`) — HTTP 200 OK (`1.3ms`) *(Healthcheck بومی `/dev/tcp` چون ایمیج فاقد `curl`/`wget` است)*
  * `symphonic-infinity` (`:7997`) — HTTP 200 OK \| Loaded: `BAAI/bge-small-en-v1.5` (`8.9ms`)
  * `symphonic-phoenix` (`:6006`, `:4317`) — HTTP 200 OK (`4.0ms`)
  * `symphonic-orchestrator` (`:8000`) — HTTP 200 OK (`1.5ms`) *(CORS محدود به `localhost`/`127.0.0.1`)*

### ب) فاز ۲ — لایه Domain و لایه Ports (`python3 scripts/verify_phase.py --phase 2`)
* **لایه Domain (`orchestrator/src/domain/` — ۸ فایل، پایتون خالص، صفر ایمپورت خارجی):**
  * `entities/chat_message.py` (`ChatMessage`, `MessageRole`, `XmlToolCall` با تشخیص فارسی و استخراج تگ‌های XML روکد)
  * `entities/code_contract.py` (`FileContract`, `TypeDefinition`, `MethodSignature` با رندر قرارداد جعبه‌سیاه بدون بدنه کد)
  * `entities/task_node.py` (`TaskPlan`, `SubTask`, `TaskStatus`, `EpisodicSummary` با ماشین وضعیت خطی/DAG و فولد حافظه)
  * `entities/doc_chunk.py` (`DocChunk` با امتیاز Reranker و رندر برای بلوک ۳)
  * `value_objects/token_budget.py` (`TokenBudget` با پروفایل‌های `default_12k`، `default_8k` و `for_context_window`)
  * `value_objects/action_fingerprint.py` (`ActionFingerprint` با هش دترمینستیک SHA-256 برای ضد لوپ)
  * `value_objects/intent_type.py` (`IntentType` و `TechStack` با تشخیص خودکار از پسوند فایل)
  * `exceptions/domain_exceptions.py` (`DomainError`, `TokenBudgetExceededError`, `CircuitOpenError`, `SyntaxValidationError`, `ContractExtractionError`, `TranspilationError`, `InvalidStateTransitionError`)
* **لایه Ports (`orchestrator/src/ports/` — ۱۰ فایل، قراردادهای `typing.Protocol`):**
  * **Outbound (۹ فایل):** `ILLMProvider` (+ `LLMGenerationConfig`), `ITokenizer`, `IPromptTranspiler` (+ `TranspiledPrompt`), `IVectorStore`, `IEmbeddingProvider`, `IRerankerProvider`, `IGraphStore`, `IStateStore`, `ICodeParser` (+ `SyntaxCheckResult`), `ITelemetrySink` (+ `TelemetryEvent`)
  * **Inbound (۱ فایل):** `IPipelineContext`, `IPipelineStage`
* **تست‌های واحد و گارد معماری (`orchestrator/tests/` — ۳ فایل، ۲۳ تست):**
  * `tests/domain/test_value_objects.py` و `tests/domain/test_entities.py`
  * `tests/ports/test_architecture_and_ports.py`: اسکن خودکار AST برای تضمین صفر وابستگی خارجی + تست سقف ۲۰۰ خط SRP برای تمام فایل‌های Domain/Ports + تست انطباق Protocolها.
  * **نتیجه اجرا در `symphonic-orchestrator`:** `23 passed in 0.12s` ✅ | `mypy --strict src/domain src/ports`: `Success: no issues found in 25 source files` ✅ | `mypy --strict tests/domain tests/ports`: `Success: no issues found in 5 source files` ✅
  * *(بهداشت فایل‌ها: کاراکترهای UTF-8 BOM باقی‌مانده از PowerShell در `__init__.py`ها پاکسازی شدند و `CODE_REVIEW.md` حذف شد).*

---

## ۴. یادداشت‌های مهندسی برای فازهای آینده
* **فاز ۴ (HUD):** پوسته پایه و WebSocket در فاز ۴ ساخته می‌شود و پنل‌های تخصصی هر مرحله به صورت تدریجی همگام با فازهای ۵ تا ۱۱ تکمیل می‌شوند.
* **فاز ۸ (`HybridRagRetrievalStage`):** پیش از فعال‌سازی مجدد `--model-id BAAI/bge-reranker-base` در `infinity` (کش ONNX آن در والیوم `symphonic_infinity_cache` ذخیره است)، بودجه رم کانتینرها بازتوزیع شود تا مجموع کل زیر `8 GB` بماند.
* **فاز ۹ (`DagTaskPlannerStage`):** با توجه به ظرفیت مدل ۷B، پیاده‌سازی با تسک‌لیست خطی ساده و قابل اتکا (`TaskPlan` خطی + `EpisodicSummary`) شروع شود.
* **فاز ۱۱ (`MicroRepairService`):** اجازه تا ۲ تلاش اصلاح سینتکسی برای نرخ موفقیت بالاتر روی مدل ۷B در نظر گرفته شود.

---

## ۵. نقشه راه فاز ۳ — گام بعدی (`LlamaCppAdapter` + `Tokenizer` + `PromptTranspiler` + درگاه OpenAI)

طبق بخش ۷ سند `ARCHITECTURE.md`:
1. **`orchestrator/src/config/settings.py`:** خواندن متغیرهای `.env` با `Pydantic BaseSettings`.
2. **`orchestrator/src/adapters/llm/llama_cpp_adapter.py`:** پیاده‌سازی `ILLMProvider` (استریم SSE و غیراستریم) و `ITokenizer` (اندپوینت `/tokenize` در `llama-server`).
3. **`orchestrator/src/adapters/llm/llm_prompt_transpiler.py`:** پیاده‌سازی `IPromptTranspiler` برای ترجمه سریع فارسی به مشخصات فنی انگلیسی (`temperature=0.0`).
4. **`orchestrator/src/presentation/schemas/openai_DTOs.py`:** مدل‌های Pydantic سازگار با استاندارد OpenAI.
5. **`orchestrator/src/presentation/api/v1_openai_router.py`:** اندپوینت‌های `/v1/chat/completions` (با پشتیبانی از `stream=true/false`) و `/v1/models`.
6. **`orchestrator/src/config/container.py` و `orchestrator/src/main.py`:** تزریق وابستگی‌ها (DI Container) و اتصال روترها.
7. **Test Gate فاز ۳:** ارسال پرامپت فارسی با `curl` به `http://localhost:8000/v1/chat/completions` و تایید ترجمه به انگلیسی فنی و دریافت استریم زنده پاسخ (همراه با تست‌های واحد و `mypy --strict`).
