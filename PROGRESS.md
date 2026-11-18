# 📋 Symphonic Orchestrator - وضعیت پیشرفت و سند انتقال نشست (Session Handover)

> **توجه برای ایجنت جدید / ادامه کار:** این سند وضعیت دقیق و به‌روز پروژه است. سند مرجع اصلی و تغییرناپذیر سیستم `ARCHITECTURE.md` است که نباید تغییر داده شود.

---

## ۱. وضعیت کلی فازها

| فاز | عنوان | وضعیت | خلاصه خروجی و نتیجه Test Gate |
| :--- | :--- | :---: | :--- |
| **فاز ۱** | **زیرساخت و سلامت (`Infrastructure & Health`)** | **تکمیل و کامیت شده (۱۰۰٪)** ✅ | ۶ کانتینر Healthy، VRAM روی `4.55 GiB / 5.10 GB`، مدل `BAAI/bge-small-en-v1.5` تاییدشده در `/models` (`verify_phase.py --phase 1`). |
| **فاز ۲** | **لایه هسته و پورت‌ها (`Domain & Ports`)** | **تکمیل و کامیت شده (۱۰۰٪)** ✅ | ۱۸ فایل Domain/Ports + ۲۷ تست واحد و گارد معماری AST/SRP، `mypy --strict` بدون خطا (`verify_phase.py --phase 2`). |
| **فاز ۳** | **آداپتورهای LLM، توکنایزر، مترجم و درگاه OpenAI** | **تکمیل و کامیت شده (۱۰۰٪)** ✅ | ۷ فایل سورس + تست‌های فاز ۳ (`32 passed`)، `mypy --strict` بدون خطا در ۳۸ فایل + تست زنده استریم SSE فارسی روی RTX 3050 (`verify_phase.py --phase 3`). |
| **فاز ۴** | **داشبورد مانیتورینگ دوگانه (`Cockpit Live HUD` + `Phoenix`)** | **آماده شروع** 🚀 | تلمتری OTel به Arize Phoenix (`:6006`) + داشبورد زنده `/hud` با WebSocket (معماری تدریجی). |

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
* **نتیجه Test Gate فاز ۳ (`python3 scripts/verify_phase.py --phase 3`):**
  * `pytest -v`: **`32 passed in 0.59s`** ✅
  * `mypy --strict`: **`Success: no issues found in 38 source files`** ✅
  * تست زنده SSE فارسی روی RTX 3050: `X-Symphonic-Transpiled: true`، `X-Symphonic-Prompt-Tokens: 49` و دریافت زنده **۱۲۰ چانک SSE** ✅

---

## ۴. یادداشت‌های مهندسی برای فازهای آینده
* **فاز ۴ (HUD):** پوسته پایه و WebSocket در فاز ۴ ساخته می‌شود و پنل‌های تخصصی هر مرحله به صورت تدریجی همگام با فازهای ۵ تا ۱۱ تکمیل می‌شوند.
* **فاز ۸ (`HybridRagRetrievalStage`):** پیش از فعال‌سازی مجدد `--model-id BAAI/bge-reranker-base` در `infinity`، بودجه رم کانتینرها بازتوزیع شود تا مجموع کل زیر `8 GB` بماند.
* **فاز ۹ (`DagTaskPlannerStage`):** شروع با تسک‌لیست خطی ساده و قابل اتکا (`TaskPlan` خطی + `EpisodicSummary`) متناسب با مدل ۷B.
* **فاز ۱۱ (`MicroRepairService`):** اجازه تا ۲ تلاش اصلاح سینتکسی برای نرخ موفقیت بالاتر روی مدل ۷B.

---

## ۵. نقشه راه فاز ۴ — گام بعدی (`Cockpit Live HUD` + `Arize Phoenix Adapter`)

طبق بخش ۷ سند `ARCHITECTURE.md`:
1. **`orchestrator/src/adapters/telemetry/phoenix_otel_adapter.py`:** ارسال Traceهای OpenTelemetry به `http://phoenix:4317`.
2. **`orchestrator/src/adapters/telemetry/websocket_hud_broadcaster.py`:** پیاده‌سازی `ITelemetrySink` برای انتشار زنده رویدادها از طریق WebSocket (`/hud/ws`).
3. **`orchestrator/src/presentation/hud/hud_router.py` و `templates/index.html`:** داشبورد Dark Mode زنده روی `http://localhost:8000/hud` برای مشاهده نوار بودجه توکن، پرامپت فارسی کنار ترجمه انگلیسی، مرحله فعال و وضعیت گاردها.
4. **Test Gate فاز ۴:** باز کردن `http://localhost:8000/hud` و `http://localhost:6006` و مشاهده زنده متریک‌های یک درخواست تستی.
