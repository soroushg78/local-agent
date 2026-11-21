# 📋 Symphonic Orchestrator - وضعیت پیشرفت و سند انتقال نشست (Session Handover)

> **توجه برای ایجنت جدید / ادامه کار:** این سند وضعیت دقیق و به‌روز پروژه است. سند مرجع اصلی و تغییرناپذیر سیستم `ARCHITECTURE.md` است که نباید تغییر داده شود.

---

## ۱. وضعیت کلی فازها

| فاز | عنوان | وضعیت | خلاصه خروجی و نتیجه Test Gate |
| :--- | :--- | :---: | :--- |
| **فاز ۱** | **زیرساخت و سلامت (`Infrastructure & Health`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۶ کانتینر Healthy، VRAM روی `4.55 GiB / 5.10 GB`، مدل `BAAI/bge-small-en-v1.5` تاییدشده در `/models` (`verify_phase.py --phase 1`). |
| **فاز ۲** | **لایه هسته و پورت‌ها (`Domain & Ports`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۱۸ فایل Domain/Ports + ۲۷ تست واحد و گارد معماری AST/SRP، `mypy --strict` بدون خطا (`verify_phase.py --phase 2`). |
| **فاز ۳** | **آداپتورهای LLM، توکنایزر، مترجم و درگاه OpenAI** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | ۷ فایل سورس + تست‌های فاز ۳ (`32 passed`)، `mypy --strict` بدون خطا در ۳۸ فایل + تست زنده استریم SSE فارسی روی RTX 3050 (`verify_phase.py --phase 3`). |
| **فاز ۴** | **داشبورد مانیتورینگ دوگانه (`Cockpit Live HUD` + `Phoenix`)** | **تکمیل و تایید شده (۱۰۰٪)** ✅ | `phoenix_otel_adapter.py`، `websocket_hud_broadcaster.py`، `hud_router.py`، `index.html` (Dark Mode با Tailwind و Alpine.js)، پورت `IHudBroadcaster`، هندلینگ خطای ۵۰۳ و Fallback ترجمه، ۴۱ تست پاس شده، `mypy --strict` در ۶۴ فایل بدون خطا، اندپوینت‌های `/hud`, `/hud/api/snapshot`, `/hud/api/test-event` تایید شده (`verify_phase.py --phase 4`). |
| **فاز ۵** | **پایپ‌لاین پایه و مراحل ۱ تا ۳ (`Sanitizer`, `Prompt Transpiler`, `Intent Router`)** | **آماده شروع** 🚀 | پیاده‌سازی Chain of Responsibility و مراحل S1 تا S3. |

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

### الف) فاز ۱ — زیرساخت و سلامت (`verify_phase.py --phase 1`)
* مدل مستقر: `qwen2.5-coder-7b-instruct-q4_k_m.gguf` (`4.68 GB` دیسک = `4.36 GiB` مبنای ۲ + کش `q8_0` با `-c 8192` ← مصرف واقعی **`4.55 GiB`**).
* هر ۶ کانتینر (`llama-server`, `falkordb`, `qdrant`, `infinity`, `phoenix`, `orchestrator`) Healthy با وابستگی سخت‌گیرانه `service_healthy` و CORS محدود به `localhost`/`127.0.0.1`.

### ب) فاز ۲ — لایه Domain و لایه Ports (`verify_phase.py --phase 2`)
* ۸ فایل Domain (`chat_message`, `code_contract`, `task_node`, `doc_chunk`, `token_budget`, `action_fingerprint`, `intent_type`, `domain_exceptions`) با صفر ایمپورت خارجی + `TaskPlan.add_step()` و ۲۷ تست شامل ۶ edge-case و گارد خودکار AST/SRP.
* ۱۰ فایل Ports (`ILLMProvider`, `ITokenizer`, `IPromptTranspiler`, `IVectorStore`, `IEmbeddingProvider`, `IRerankerProvider`, `IGraphStore`, `IStateStore`, `ICodeParser`, `ITelemetrySink`, `IPipelineStage` / `IPipelineContext`).

### ج) فاز ۳ — آداپتور LLM، توکنایزر، مترجم و درگاه OpenAI (`verify_phase.py --phase 3`)
* **`src/config/settings.py`:** خواندن تایپ‌شده تنظیمات `.env` با `Pydantic BaseSettings`.
* **`src/adapters/llm/llama_cpp_adapter.py`:** پیاده‌سازی `ILLMProvider` (تکمیل و استریم SSE) و `ITokenizer` (شمارش دقیق از اندپوینت `/tokenize` در `llama-server`).
* **`src/adapters/llm/llm_prompt_transpiler.py`:** پیاده‌سازی `IPromptTranspiler` برای ترجمه دقیق فارسی به انگلیسی فنی (`temperature=0.0`) و عبور مستقیم پرامپت‌های انگلیسی بدون مصرف LLM.
* **`src/presentation/schemas/openai_DTOs.py` و `src/presentation/api/v1_openai_router.py`:** اندپوینت‌های `/v1/models` و `/v1/chat/completions` (پشتیبانی کامل از `stream=true` و `stream=false` + هدرهای `X-Symphonic-Transpiled`، `X-Symphonic-Transpiled-Spec` و `X-Symphonic-Prompt-Tokens`).
* **`src/config/container.py` و `src/main.py`:** سیم‌کشی DI Container با FastAPI lifespan و کارخانه تست‌پذیر `create_app()`.

### د) فاز ۴ — داشبورد مانیتورینگ دوگانه (`verify_phase.py --phase 4`)
* **`src/adapters/telemetry/websocket_hud_broadcaster.py`:** پیاده‌سازی `ITelemetrySink` با مدیریت کلاینت‌های WebSocket، استریم بی‌درنگ رویدادهای خط لوله و توزیع Snapshot اولیه به محض اتصال کلاینت جدید.
* **`src/adapters/telemetry/phoenix_otel_adapter.py`:** پیاده‌سازی `ITelemetrySink` برای ارسال اسپن‌ها و تریس‌های OpenTelemetry به OTLP gRPC endpoint در Arize Phoenix با پشتیبانی تاب‌آور از حالت Graceful Mock.
* **`src/presentation/hud/hud_router.py`:** روتر سرویس داشبورد شامل `GET /hud`، `WebSocket /hud/ws`، `GET /hud/api/snapshot` و `POST /hud/api/test-event`.
* **`src/presentation/hud/templates/index.html`:** داشبورد تک‌صفحه‌ای زنده Dark Mode (با Tailwind CSS و Alpine.js) نمایش‌دهنده:
  1. نوار بودجه‌بندی دقیق توکن هر بلوک (System, Black-Box Contracts, RAG, History, User Prompt, Output Reserve).
  2. استودیوی ترجمه دو زبانه (پرامپت اصلی فارسی کاربر در کنار نسخه انگلیسی فنی).
  3. وضعیت گام‌های پایپ‌لاین (Stage 1 تا Stage 9).
  4. کارت‌های پایش وضعیت `Circuit Breaker` (ضد لوپ)، `Dependency Interceptor` و `AST Syntax Guard`.
  5. لاگ استریم زنده رویدادهای تلمتری با قابلیت تست مستقیم از طریق دکمه شبیه‌سازی در رابط کاربری.
* **نتیجه Test Gate فاز ۴ (`py scripts/verify_phase.py --phase 4`):**
  * `pytest -v`: **`41 passed in 1.84s`** ✅ (شامل تست‌های تاب‌آوری ۵۰۳، Session-Id و Fallback ترجمه)
  * `mypy --strict`: **`Success: no issues found in 64 source files`** ✅
  * تست اندپوینت‌های `/hud` (HTTP 200)، `/hud/api/snapshot` (HTTP 200)، `/hud/api/test-event` (HTTP 200) ✅

---

## ۴. یادداشت‌های مهندسی برای فازهای آینده
* **فاز ۵ (`Sanitizer`, `Prompt Transpiler`, `Intent Router`):** پیاده‌سازی `PipelineContext` و مراحل اولیه پایپ‌لاین.
* **فاز ۸ (`HybridRagRetrievalStage`):** پیش از فعال‌سازی مجدد `--model-id BAAI/bge-reranker-base` در `infinity`، بودجه رم کانتینرها بازتوزیع شود تا مجموع کل زیر `8 GB` بماند.
* **فاز ۹ (`DagTaskPlannerStage`):** شروع با تسک‌لیست خطی ساده و قابل اتکا (`TaskPlan` خطی + `EpisodicSummary`) متناسب با مدل ۷B.
* **فاز ۱۱ (`MicroRepairService`):** اجازه تا ۲ تلاش اصلاح سینتکسی برای نرخ موفقیت بالاتر روی مدل ۷B.

---

## ۵. نقشه راه فاز ۵ — گام بعدی (`Pipeline Core & Stages 1-3`)

طبق بخش ۷ سند `ARCHITECTURE.md`:
1. **`orchestrator/src/application/context/pipeline_context.py`:** شیء حامل وضعیت در طول اجرای یک درخواست.
2. **`orchestrator/src/application/stages/s1_history_sanitizer.py`:** پاکسازی محتوای فایل‌های قدیمی و Stack Traceها.
3. **`orchestrator/src/application/stages/s2_prompt_transpiler.py`:** اتصال مرحله ۲ به IPromptTranspiler.
4. **`orchestrator/src/application/stages/s3_intent_router.py`:** تشخیص نیت درخواست (`DIRECT_EDIT`, `COMPLEX_DAG`, `TOOL_ACK`) و تشخیص استک فعال.
5. **Test Gate فاز ۵:** ارسال تاریخچه شلوغ + سوال فارسی و مشاهده فشرده‌سازی تاریخچه و ترجمه فنی در `/hud`.
