# 📋 Symphonic Orchestrator - وضعیت پیشرفت و سند انتقال نشست (Session Handover)

> **توجه برای ایجنت جدید:** این سند خلاصه‌ی دقیق تمام اقدامات انجام‌شده در نشست جاری است تا بتوانید دقیقاً از نقطه‌ی توقف ادامه دهید. سند مرجع و تغییرناپذیر سیستم `ARCHITECTURE.md` است که باید قوانین آن مو به مو رعایت شوند.

---

## ۱. مشخصات عمومی پروژه و مخزن گیت
* **مخزن گیت‌هاب:** [https://github.com/soroushg78/local-agent](https://github.com/soroushg78/local-agent)
* **شاخه فعال:** `main`
* **معماری:** هگزاگونال (Ports & Adapters) طبق استاندارد `ARCHITECTURE.md`.
* **محدودیت سخت‌افزاری:** کارت گرافیک `NVIDIA GeForce RTX 3050 Laptop (6GB VRAM)` — سقف مجاز مصرف در WSL2: حداکثر **5.10 GB**.
* **گردش کار توسعه (Dual Environment):**
  * **محیط ویندوز (`C:\python`):** صرفاً برای توسعه و کدنویسی با هوش مصنوعی و پوش به گیت‌هاب.
  * **محیط لینوکس WSL2 (`/home/soroush/python` در یوزر `soroush`):** فایل‌سیستم بومی `ext4` برای اجرای کانتینرهای داکر بدون گلوگاه فایل‌سیستم و دسترسی مستقیم به GPU.

---

## ۲. تحویل‌های تکمیل‌شده در فاز ۱ (Infrastructure & Health)

### ۲.۱. ساختار پوشه‌ها و پکیج‌ها (Directory Tree)
* ساختار کامل هگزاگونال ایجاد شده و در تمام بسته‌ها فایل‌های تمیز `__init__.py` حاوی Docstring معماری قرار گرفته‌اند:
  * `domain/` (`entities`, `value_objects`, `exceptions`)
  * `ports/` (`inbound`, `outbound`)
  * `application/` (`context`, `stages`, `stream`, `services`)
  * `adapters/` (`llm`, `vector`, `embedding`, `graph_and_state`, `parser`, `telemetry`)
  * `presentation/` (`api`, `schemas`, `hud`, `templates`)
  * `tests/` (`domain`, `ports`, `application`, `adapters`)
  * `docs_corpus/` (`golang`, `laravel`, `react`, `inertia`)
  * `models/`
  * `scripts/`

### ۲.۲. فایل‌های زیرساخت و متغیرهای محیطی
* **`docker-compose.yml`:** تعریف کامل هر ۶ سرویس (`llama-server`, `falkordb`, `qdrant`, `infinity`, `phoenix`, `orchestrator`)، شبکه داخلی `symphonic-net`، دسترسی GPU اختصاصی به llama-server، فلگ‌های کش KV (`-fa on -ctk q8_0 -ctv q8_0 -c 8192`) و سقف مجموع RAM هشت گیگابایت.
  * *اصلاحات اعمال‌شده:* تغییر ایمیج llama-server به `ghcr.io/ggml-org/llama.cpp:server-cuda` و phoenix به `arizephoenix/phoenix:latest`.
* **`.env` و `.env.example`:** پیکربندی کامل سرویس‌ها و پورت‌ها با تنظیمات مدل `Q4_K_M` و کانتکست ۸۱۹۲.
* **`orchestrator/pyproject.toml`:** پکیج‌بندی استاندارد با کتابخانه‌های سازگار `tree-sitter>=0.23.0`، `tree-sitter-go`، `tree-sitter-php`، `tree-sitter-typescript`، `fastapi`، `uvicorn`، `httpx`، `pydantic-settings`، `redis`، `falkordb`، `qdrant-client`، `arize-phoenix-otel`، `pytest` و `mypy`.
* **`orchestrator/Dockerfile`:** ایمیج `python:3.12-slim-bookworm` با ابزارهای کامپایل C (`build-essential`, `curl`).
* **`orchestrator/src/main.py`:** اندپوینت موقت `/health` فاز ۱.
* **`scripts/verify_phase.py`:** اسکریپت تست خودکار با پایتون خالص (بدون وابستگی خارجی) برای پایش سلامت ۶ کانتینر و سنجش VRAM با `nvidia-smi`.

---

## ۳. وضعیت دقیق مدل هوش مصنوعی (GGUF)
* مدل **`Qwen2.5-Coder-7B-Instruct`** با کوانتایز **`Q4_K_M`** (حجم **۴.۶۸ گیگابایت** = ۴,۶۸۳,۰۷۴,۰۴۸ بایت) از بلاب‌های Ollama استخراج شد و هدر `GGUF` آن تایید شد.
* مدل هم در مسیر ویندوز و هم به صورت Native در فایل‌سیستم WSL2 در آدرس زیر کپی شده و آماده است:
  `/home/soroush/python/models/qwen2.5-coder-7b-instruct-q4_k_m.gguf`
* مقدار کانتکست در `.env` روی `8192` قرار دارد که مصرف نهایی VRAM را روی حدود **~۴.۸۵ گیگابایت** نگه می‌دارد (کاملاً زیر سقف ۵.۱۰ گیگابایت RTX 3050).

---

## ۴. وضعیت دانلود و ایمیج‌های داکر تا این لحظه

| نام سرویس | ایمیج داکر | وضعیت | حجم دانلود شده |
| :--- | :--- | :---: | :---: |
| **`falkordb`** | `falkordb/falkordb:latest` | **آماده (۱۰۰٪)** ✅ | ۶۸۴ مگابایت |
| **`qdrant`** | `qdrant/qdrant:latest` | **آماده (۱۰۰٪)** ✅ | ۲۸۲ مگابایت |
| **`infinity`** | `michaelf34/infinity:latest-cpu` | **آماده (۱۰۰٪)** ✅ | ۳.۶۳ گیگابایت |
| **`phoenix`** | `arizephoenix/phoenix:latest` | **آماده (۱۰۰٪)** ✅ | ۱.۴۴ گیگابایت |
| **`orchestrator`** | `python-orchestrator:latest` | **بیلد شده (۱۰۰٪)** ✅ | ۸۳۷ مگابایت |
| **`llama-server`** | `ghcr.io/ggml-org/llama.cpp:server-cuda` | **در حال تکمیل (~۱.۸GB مانده)** ⏳ | لایه‌های پایه دانلود شده، لایه CUDA مانده |

> تمام لایه‌های دانلودشده فوق در کش لوکال داکر ذخیره هستند و نیازی به دانلود مجدد ندارند.

---

## ۵. گام‌های دقیق برای تکمیل فاز ۱ در نشست بعدی

به محض شروع کار در نشست جدید، دستورات زیر در ترمینال **WSL** (در مسیر `/home/soroush/python`) اجرا می‌شوند:

۱. **ادامه دانلود آخرین ایمیج و بالا آوردن کانتینرها:**
   ```bash
   cd /home/soroush/python
   docker compose up -d
   ```
   *(داکر ادامه‌ی لایه ۱.۸ گیگابایتی `llama-server` را دانلود می‌کند و هر ۶ کانتینر را استارت می‌زند).*

۲. **ارزیابی سلامت و سقف VRAM:**
   ```bash
   python3 scripts/verify_phase.py --wait 60
   ```
   *(پس از تایید پیام سبز `ALL CHECKS PASSED`، فاز ۱ رسماً خاتمه می‌یابد).*

۳. **ورود مستقیم به فاز ۲:**
   شروع پیاده‌سازی بخش ۷ سند `ARCHITECTURE.md`:
   * کدنویسی لایه Domain: `chat_message.py`, `task_node.py`, `code_contract.py`, `doc_chunk.py`, `token_budget.py`, `action_fingerprint.py`, `intent_type.py`, `domain_exceptions.py`.
   * کدنویسی لایه Ports: اینترفیس‌های `typing.Protocol` در `ports/outbound/` و `ports/inbound/`.
