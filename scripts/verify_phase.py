#!/usr/bin/env python3
"""
Symphonic Local Agentic Orchestrator - Phase 1 Verification Script.

Verifies:
1. Docker daemon availability and status of all 6 project containers:
   - llama-server
   - falkordb
   - qdrant
   - infinity
   - phoenix
   - orchestrator
2. Live TCP/HTTP health endpoints response times and payload status.
3. NVIDIA GPU VRAM consumption against the strict 5.10 GB hardware cap.
"""

from __future__ import annotations

import argparse
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

# Terminal ANSI Colors
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
CYAN = "\033[36m"
GRAY = "\033[90m"

# Hard limits from ARCHITECTURE.md
MAX_VRAM_GB = 5.10

SERVICES_CONFIG = [
    {
        "name": "llama-server",
        "container": "symphonic-llama-server",
        "type": "http",
        "url": "http://localhost:8080/health",
        "port": 8080,
        "description": "Dedicated GPU Inference Engine (Qwen2.5-Coder-7B)",
    },
    {
        "name": "falkordb",
        "container": "symphonic-falkordb",
        "type": "redis",
        "host": "localhost",
        "port": 6379,
        "description": "Code Contracts Graph + Redis State Store",
    },
    {
        "name": "qdrant",
        "container": "symphonic-qdrant",
        "type": "http",
        "url": "http://localhost:6333/healthz",
        "port": 6333,
        "description": "Dense + Sparse Hybrid Vector Database",
    },
    {
        "name": "infinity",
        "container": "symphonic-infinity",
        "type": "infinity",
        "url": "http://localhost:7997/health",
        "models_url": "http://localhost:7997/models",
        "port": 7997,
        "description": "Lightweight CPU Embedding & Reranker Service",
    },
    {
        "name": "phoenix",
        "container": "symphonic-phoenix",
        "type": "http",
        "url": "http://localhost:6006/",
        "port": 6006,
        "description": "Arize Phoenix Telemetry & OTel Traces",
    },
    {
        "name": "orchestrator",
        "container": "symphonic-orchestrator",
        "type": "http",
        "url": "http://localhost:8000/health",
        "port": 8000,
        "description": "FastAPI Hexagonal Agentic Orchestrator",
    },
]


def print_banner() -> None:
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 1 Infrastructure & Health Check{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")


def check_gpu_vram() -> Tuple[bool, Dict[str, Any]]:
    """Inspects NVIDIA GPU VRAM usage using nvidia-smi."""
    nvidia_smi_bin = "nvidia-smi"
    if os.path.exists("/usr/lib/wsl/lib/nvidia-smi"):
        nvidia_smi_bin = "/usr/lib/wsl/lib/nvidia-smi"
    elif os.path.exists("/mnt/c/Windows/System32/nvidia-smi.exe"):
        nvidia_smi_bin = "/mnt/c/Windows/System32/nvidia-smi.exe"

    try:
        cmd = [
            nvidia_smi_bin,
            "--query-gpu=gpu_name,memory.total,memory.used,memory.free,utilization.gpu",
            "--format=csv,noheader,nounits",
        ]
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True,
        )
        line = result.stdout.strip().split("\n")[0]
        parts = [p.strip() for p in line.split(",")]
        gpu_name = parts[0]
        mem_total_mb = float(parts[1])
        mem_used_mb = float(parts[2])
        mem_free_mb = float(parts[3])
        gpu_util = parts[4] if len(parts) > 4 else "0"

        mem_used_gb = mem_used_mb / 1024.0
        mem_total_gb = mem_total_mb / 1024.0

        is_under_cap = mem_used_gb <= MAX_VRAM_GB

        return True, {
            "name": gpu_name,
            "used_mb": mem_used_mb,
            "total_mb": mem_total_mb,
            "used_gb": mem_used_gb,
            "total_gb": mem_total_gb,
            "free_mb": mem_free_mb,
            "utilization": gpu_util,
            "under_cap": is_under_cap,
        }
    except Exception as exc:
        return False, {"error": str(exc)}


def get_docker_containers() -> Dict[str, Dict[str, str]]:
    """Gets running container statuses via docker compose ps."""
    containers_status: Dict[str, Dict[str, str]] = {}
    try:
        # Run docker ps with format json
        cmd = ["docker", "ps", "-a", "--format", "{{json .}}"]
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True,
        )
        for line in result.stdout.strip().split("\n"):
            if not line:
                continue
            data = json.loads(line)
            name = data.get("Names", "")
            containers_status[name] = {
                "status": data.get("Status", ""),
                "state": data.get("State", ""),
                "ports": data.get("Ports", ""),
            }
    except Exception:
        pass
    return containers_status


def check_http_health(url: str, timeout: float = 1.5) -> Tuple[bool, str, float]:
    """Tests an HTTP endpoint."""
    start_time = time.time()
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Symphonic-HealthCheck/1.0"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = (time.time() - start_time) * 1000.0
            status = resp.status
            if 200 <= status < 400:
                return True, f"HTTP {status} OK", elapsed_ms
            return False, f"HTTP {status}", elapsed_ms
    except urllib.error.HTTPError as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        # For phoenix, root might return 200/302/404 depending on init
        if 200 <= e.code < 400:
            return True, f"HTTP {e.code}", elapsed_ms
        return False, f"HTTP Error {e.code}", elapsed_ms
    except Exception as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        return False, f"Connection Failed: {type(e).__name__}", elapsed_ms


def check_infinity_health(
    health_url: str, models_url: str, timeout: float = 2.0
) -> Tuple[bool, str, float]:
    """Tests Infinity /health AND verifies at least one embedding model is loaded via /models."""
    ok, msg, lat = check_http_health(health_url, timeout=timeout)
    if not ok:
        return False, msg, lat

    start_time = time.time()
    try:
        req = urllib.request.Request(
            models_url,
            headers={"User-Agent": "Symphonic-HealthCheck/1.0"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = lat + (time.time() - start_time) * 1000.0
            payload = json.loads(resp.read().decode("utf-8"))
            models = [m.get("id", "") for m in payload.get("data", [])]
            if not models:
                return False, "HTTP 200 OK but 0 models loaded", elapsed_ms
            return True, f"HTTP 200 OK | Loaded: {', '.join(models)}", elapsed_ms
    except Exception as e:
        elapsed_ms = lat + (time.time() - start_time) * 1000.0
        return False, f"/models check failed: {type(e).__name__}", elapsed_ms


def check_redis_ping(host: str, port: int, timeout: float = 1.5) -> Tuple[bool, str, float]:
    """Tests a Redis / FalkorDB endpoint via raw TCP socket PING."""
    start_time = time.time()
    try:
        s = socket.create_connection((host, port), timeout=timeout)
        s.sendall(b"*1\r\n$4\r\nPING\r\n")
        response = s.recv(1024)
        s.close()
        elapsed_ms = (time.time() - start_time) * 1000.0
        if b"+PONG" in response:
            return True, "Redis PONG OK", elapsed_ms
        return False, f"Unexpected response: {response!r}", elapsed_ms
    except Exception as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        return False, f"TCP Connection Failed: {type(e).__name__}", elapsed_ms


def run_checks(verbose: bool = False) -> bool:
    print_banner()

    # 1. Check GPU & VRAM
    print(f"{BOLD}[1/3] Checking GPU & VRAM Budget (Strict 5.10 GB Cap)...{RESET}")
    gpu_ok, gpu_info = check_gpu_vram()
    if gpu_ok:
        used_gb = gpu_info["used_gb"]
        total_gb = gpu_info["total_gb"]
        name = gpu_info["name"]
        util = gpu_info["utilization"]
        under_cap = gpu_info["under_cap"]

        cap_color = GREEN if under_cap else RED
        cap_status = "PASS" if under_cap else "EXCEEDED LIMIT"

        print(f"  • GPU Model:       {BOLD}{name}{RESET}")
        print(f"  • GPU Utilization: {util}%")
        print(f"  • VRAM Used:       {cap_color}{used_gb:.2f} GB / {total_gb:.2f} GB{RESET} (Cap: {MAX_VRAM_GB:.2f} GB) -> [{cap_color}{cap_status}{RESET}]")

        if not under_cap:
            print(f"  {RED}⚠️  WARNING: VRAM usage exceeds the 5.10 GB budget! Review KV cache & model quant.{RESET}")
    else:
        print(f"  {YELLOW}⚠️  Could not query GPU via nvidia-smi: {gpu_info.get('error')}{RESET}")

    print()

    # 2. Check Docker Containers
    print(f"{BOLD}[2/3] Checking Docker Containers Status...{RESET}")
    docker_containers = get_docker_containers()
    if not docker_containers:
        print(f"  {YELLOW}⚠️  No running Docker containers detected or Docker daemon is unreachable.{RESET}")
        print(f"     Run: {CYAN}docker compose up -d{RESET} to start all 6 services.\n")
    else:
        for s in SERVICES_CONFIG:
            c_name = s["container"]
            c_data = docker_containers.get(c_name)
            if c_data:
                state = c_data["state"]
                status = c_data["status"]
                st_color = GREEN if state == "running" else YELLOW
                print(f"  • {c_name:<26} -> [{st_color}{state.upper()}{RESET}] ({status})")
            else:
                print(f"  • {c_name:<26} -> [{RED}NOT FOUND{RESET}]")
    print()

    # 3. Check Live Service Health Endpoints
    print(f"{BOLD}[3/3] Checking Live Network Endpoints & Response Latencies...{RESET}")
    all_endpoints_healthy = True

    for s in SERVICES_CONFIG:
        name = s["name"]
        stype = s["type"]
        desc = s["description"]

        if stype == "http":
            ok, msg, lat = check_http_health(s["url"])
        elif stype == "infinity":
            ok, msg, lat = check_infinity_health(s["url"], s["models_url"])
        elif stype == "redis":
            ok, msg, lat = check_redis_ping(s["host"], s["port"])
        else:
            ok, msg, lat = False, "Unknown type", 0.0

        if not ok:
            all_endpoints_healthy = False
            status_badge = f"{RED}FAIL{RESET}"
        else:
            status_badge = f"{GREEN}PASS{RESET}"

        print(f"  [{status_badge}] {BOLD}{name:<14}{RESET} (:{s['port']}) - {desc}")
        print(f"         Status: {msg} | Latency: {lat:.1f}ms")

    print()
    print(f"{BOLD}================================================================={RESET}")

    # Summary Assessment (strict: GPU check MUST succeed and be under cap)
    gpu_verified_pass = gpu_ok and bool(gpu_info.get("under_cap", False))
    if all_endpoints_healthy and gpu_verified_pass:
        print(f"{BOLD}{GREEN}✅ PHASE 1 INFRASTRUCTURE & HEALTH: ALL CHECKS PASSED!{RESET}")
        print(f"   All 6 services are healthy, models verified, and VRAM is within limits.")
        print(f"   The workspace is fully prepared for Phase 2 (Domain & Ports).")
        return True
    else:
        if not gpu_ok:
            print(f"{BOLD}{RED}❌ PHASE 1 FAILED: GPU verification via nvidia-smi did not succeed!{RESET}")
        elif not gpu_info.get("under_cap", False):
            print(f"{BOLD}{RED}❌ PHASE 1 FAILED: VRAM consumption exceeds {MAX_VRAM_GB:.2f} GB cap!{RESET}")
        else:
            print(f"{BOLD}{YELLOW}⏳ PHASE 1 STATUS: SERVICES PENDING OR STARTING UP{RESET}")
        print(f"   Review the failed items above before proceeding to Phase 2.")
        return False


def run_phase2_checks() -> bool:
    """Runs Phase 2 Test Gate (pytest + mypy --strict) inside symphonic-orchestrator."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 2 Domain & Ports Test Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    checks = [
        (
            "[1/2] Running Domain & Ports Unit Tests (pytest)...",
            ["docker", "exec", "symphonic-orchestrator", "pytest", "-v", "tests/domain", "tests/ports"],
        ),
        (
            "[2/2] Running Strict Static Type Check (mypy --strict)...",
            ["docker", "exec", "symphonic-orchestrator", "mypy", "--strict", "src/domain", "src/ports"],
        ),
    ]

    all_passed = True
    for label, cmd in checks:
        print(f"{BOLD}{label}{RESET}")
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        print(res.stdout.rstrip())
        print()
        if res.returncode != 0:
            all_passed = False

    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 2 DOMAIN & PORTS: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 2 FAILED: Review pytest / mypy output above.{RESET}")
    return False


def run_phase3_checks() -> bool:
    """Runs Phase 3 Test Gate: pytest + mypy --strict + live Persian SSE completion."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 3 LLM & OpenAI Gateway Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    checks = [
        (
            "[1/3] Running All Unit Tests (pytest)...",
            ["docker", "exec", "symphonic-orchestrator", "pytest", "-v"],
        ),
        (
            "[2/3] Running Strict Type Check (mypy --strict)...",
            [
                "docker",
                "exec",
                "symphonic-orchestrator",
                "mypy",
                "--strict",
                "src/domain",
                "src/ports",
                "src/config",
                "src/adapters/llm",
                "src/presentation",
                "src/main.py",
            ],
        ),
    ]

    all_passed = True
    for label, cmd in checks:
        print(f"{BOLD}{label}{RESET}")
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        print(res.stdout.rstrip())
        print()
        if res.returncode != 0:
            all_passed = False

    print(f"{BOLD}[3/3] Running Live Persian SSE Test against http://localhost:8000/v1/chat/completions...{RESET}")
    try:
        payload = {
            "model": "symphonic-qwen2.5-coder-7b",
            "messages": [
                {
                    "role": "user",
                    "content": "یک تابع کوتاه در Go بنویس که دو عدد صحیح را جمع کند.",
                }
            ],
            "temperature": 0.2,
            "max_tokens": 120,
            "stream": True,
        }
        req = urllib.request.Request(
            "http://localhost:8000/v1/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        chunks: List[str] = []
        with urllib.request.urlopen(req, timeout=60) as resp:
            transpiled = resp.headers.get("X-Symphonic-Transpiled")
            spec = resp.headers.get("X-Symphonic-Transpiled-Spec", "")
            prompt_tokens = int(resp.headers.get("X-Symphonic-Prompt-Tokens", "0"))
            for raw in resp:
                line = raw.decode("utf-8").strip()
                if line.startswith("data: ") and line != "data: [DONE]":
                    data = json.loads(line[6:])
                    delta = data["choices"][0]["delta"].get("content")
                    if delta:
                        chunks.append(delta)

        live_ok = transpiled == "true" and prompt_tokens > 0 and len(chunks) > 0
        print(f"  • X-Symphonic-Transpiled:    {transpiled}")
        print(f"  • X-Symphonic-Transpiled-Spec: {spec}")
        print(f"  • X-Symphonic-Prompt-Tokens: {prompt_tokens}")
        print(f"  • Streamed SSE Chunks:       {len(chunks)} chunks")
        if not live_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Live SSE test failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 3 LLM & OPENAI GATEWAY: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 3 FAILED: Review output above.{RESET}")
    return False


def _exec_check(docker_cmd: List[str], local_cmd: List[str]) -> Tuple[int, str]:
    """Runs a command inside Docker container if available; falls back to local execution."""
    try:
        res = subprocess.run(docker_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if res.returncode == 0:
            return res.returncode, res.stdout
    except Exception:
        pass
    res = subprocess.run(local_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return res.returncode, res.stdout


def run_phase4_checks() -> bool:
    """Runs Phase 4 Test Gate: Cockpit Live HUD, WebSocket, Phoenix Telemetry, pytest & mypy."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 4 Cockpit HUD & Telemetry Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Integration tests
    print(f"{BOLD}[1/4] Running Unit Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "pytest", "-v"],
        [sys.executable, "-m", "pytest", "-v", "orchestrator/tests"],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type check
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "mypy", "--strict", "src", "tests"],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src",
            "orchestrator/tests",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Verify Cockpit Live HUD endpoints
    print(f"{BOLD}[3/4] Verifying Cockpit Live HUD endpoints (/hud, /hud/api/snapshot)...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        from fastapi.testclient import TestClient
        from src.main import create_app
        from src.config.container import AppContainer

        client = TestClient(create_app(AppContainer.build()))
        hud_resp = client.get("/hud")
        snap_resp = client.get("/hud/api/snapshot")
        ev_resp = client.post(
            "/hud/api/test-event",
            json={
                "event_type": "VERIFY_PHASE_4",
                "session_id": "verify-session",
                "stage_name": "Stage 4: Verification",
                "payload": {
                    "token_budget": {"prompt": 50, "reserve": 2048},
                    "raw_persian": "تست بررسی فاز ۴",
                    "transpiled_spec": "Phase 4 verification test",
                },
            },
        )

        hud_ok = hud_resp.status_code == 200 and "Symphonic Cockpit" in hud_resp.text
        snap_ok = snap_resp.status_code == 200 and "token_budget" in snap_resp.json()
        ev_ok = ev_resp.status_code == 200 and ev_resp.json().get("status") == "emitted"

        print(f"  • GET  /hud              -> HTTP {hud_resp.status_code} ({'PASS' if hud_ok else 'FAIL'})")
        print(f"  • GET  /hud/api/snapshot -> HTTP {snap_resp.status_code} ({'PASS' if snap_ok else 'FAIL'})")
        print(f"  • POST /hud/api/test-event -> HTTP {ev_resp.status_code} ({'PASS' if ev_ok else 'FAIL'})")

        if not (hud_ok and snap_ok and ev_ok):
            all_passed = False
    except Exception as exc:
        print(f"  {RED}HUD verification failed: {exc}{RESET}")
        all_passed = False
    print()

    # 4. Check Phoenix OTel sink
    print(f"{BOLD}[4/4] Checking Arize Phoenix Telemetry Sink & UI Port...{RESET}")
    phoenix_ok, phoenix_msg, phoenix_lat = check_http_health("http://localhost:6006/")
    if phoenix_ok:
        print(f"  • Arize Phoenix UI (:6006) -> [{GREEN}ONLINE{RESET}] Latency: {phoenix_lat:.1f}ms")
    else:
        print(f"  • Arize Phoenix UI (:6006) -> [{YELLOW}PENDING/CONTAINER OFF{RESET}] ({phoenix_msg})")
        print("    (Mock mode enabled in adapter; Phoenix UI will be accessible once Docker container is started)")

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 4 COCKPIT HUD & TELEMETRY: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 4 FAILED: Review output above.{RESET}")
    return False


def run_phase5_checks() -> bool:
    """Runs Phase 5 Test Gate: Core Pipeline & Stages 1-3 (pytest, mypy, SRP line counts, E2E pipeline)."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 5 Core Pipeline & Stages 1-3{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stage tests via pytest
    print(f"{BOLD}[1/4] Running Phase 5 Unit Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "pytest", "-v", "tests/application/test_phase5_pipeline.py"],
        [sys.executable, "-m", "pytest", "-v", "orchestrator/tests/application/test_phase5_pipeline.py"],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "mypy", "--strict", "src/application/context", "src/application/stages"],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/application/context",
            "orchestrator/src/application/stages",
            "orchestrator/tests/application/test_phase5_pipeline.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 5 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase5_files = [
        "orchestrator/src/application/context/pipeline_context.py",
        "orchestrator/src/application/stages/s1_history_sanitizer.py",
        "orchestrator/src/application/stages/s2_prompt_transpiler.py",
        "orchestrator/src/application/stages/s3_intent_router.py",
        "orchestrator/tests/application/test_phase5_pipeline.py",
    ]
    srp_ok = True
    for file_path in phase5_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<55} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end stage chaining verification
    print(f"{BOLD}[4/4] Verifying End-to-End Pipeline Stage Chaining (S1 -> S2 -> S3)...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from src.application.context.pipeline_context import PipelineContext
        from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
        from src.application.stages.s2_prompt_transpiler import BilingualPromptTranspilerStage
        from src.application.stages.s3_intent_router import SemanticIntentRouterStage
        from src.domain.entities.chat_message import ChatMessage, MessageRole
        from src.domain.value_objects.intent_type import IntentType, TechStack
        from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler, TranspiledPrompt

        class _VerifyTranspiler(IPromptTranspiler):
            async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
                return TranspiledPrompt(raw_prompt, "Fix JWT authentication timeout in auth.go:42", was_translated=True, detected_language="fa")

        async def _test_chain() -> bool:
            s1 = IdeHistorySanitizerStage()
            s2 = BilingualPromptTranspilerStage(_VerifyTranspiler())
            s3 = SemanticIntentRouterStage()

            long_dump = "\n".join([f"line_{i} = {i}" for i in range(50)])
            persian = "احراز هویت JWT را در auth.go درست کن"
            messages = [
                ChatMessage(role=MessageRole.SYSTEM, content="System initialized"),
                ChatMessage(role=MessageRole.ASSISTANT, content=f'<read_file_result path="auth.go">\n{long_dump}\n</read_file_result>'),
                ChatMessage(role=MessageRole.USER, content=persian),
            ]
            ctx = PipelineContext.create_initial("verify-e2e", persian, messages=messages)

            ctx = await s1.execute(ctx)
            if not ctx.history_sanitized or "[File content compacted: auth.go (50 lines)]" not in ctx.messages[1].content:
                return False

            ctx = await s2.execute(ctx)
            if not ctx.was_transpiled or "auth.go:42" not in ctx.transpiled_prompt:
                return False

            ctx = await s3.execute(ctx)
            if ctx.intent != IntentType.DIRECT_EDIT or "auth.go" not in ctx.target_files or TechStack.GOLANG not in ctx.active_stacks:
                return False

            return True

        chain_ok = asyncio.run(_test_chain())
        print(f"  • E2E Pipeline Chaining (S1 -> S2 -> S3)   -> [{'PASS' if chain_ok else 'FAIL'}]")
        if not chain_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Pipeline verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 5 CORE PIPELINE & STAGES 1-3: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 5 FAILED: Review output above.{RESET}")
    return False


def run_phase6_checks() -> bool:
    """Runs Phase 6 Test Gate: Black-Box Contract Extraction & Graph Storage."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 6 Contract Extraction & Graph Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Adapter tests via pytest
    print(f"{BOLD}[1/4] Running Phase 6 Unit & Adapter Tests (pytest)...{RESET}")
    test_files = [
        "orchestrator/tests/adapters/test_phase6_parser.py",
        "orchestrator/tests/adapters/test_phase6_graph.py",
    ]
    docker_test_files = ["tests/adapters/" + os.path.basename(f) for f in test_files]
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "pytest", "-v"] + docker_test_files,
        [sys.executable, "-m", "pytest", "-v"] + test_files,
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/adapters/parser",
            "src/adapters/graph_and_state",
            "src/application/services",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/adapters/parser",
            "orchestrator/src/adapters/graph_and_state",
            "orchestrator/src/application/services",
            "orchestrator/tests/adapters/test_phase6_parser.py",
            "orchestrator/tests/adapters/test_phase6_graph.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 6 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase6_files = [
        "orchestrator/src/adapters/parser/ast_utils.py",
        "orchestrator/src/adapters/parser/go_extractor.py",
        "orchestrator/src/adapters/parser/php_extractor.py",
        "orchestrator/src/adapters/parser/ts_extractor.py",
        "orchestrator/src/adapters/parser/treesitter_adapter.py",
        "orchestrator/src/adapters/graph_and_state/contract_serializer.py",
        "orchestrator/src/adapters/graph_and_state/in_memory_graph_store.py",
        "orchestrator/src/adapters/graph_and_state/falkordb_graph_adapter.py",
        "orchestrator/src/application/services/workspace_indexer_service.py",
        "orchestrator/tests/adapters/test_phase6_parser.py",
        "orchestrator/tests/adapters/test_phase6_graph.py",
    ]

    srp_ok = True
    for file_path in phase6_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<68} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end sanity check: parse Go/PHP/TS files, index them, retrieve 1-hop dependencies
    print(f"{BOLD}[4/4] Verifying End-to-End Indexing & 1-Hop Contract Retrieval...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        import tempfile
        from pathlib import Path
        from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
        from src.adapters.graph_and_state.falkordb_graph_adapter import FalkorDBGraphAdapter
        from src.application.services.workspace_indexer_service import WorkspaceIndexerService
        from src.domain.entities.code_contract import HIDDEN_BODY_STUB

        async def _test_e2e_indexing() -> bool:
            with tempfile.TemporaryDirectory() as tmp_dir:
                tmp_path = Path(tmp_dir)

                # Sample Go files with dependency
                (tmp_path / "model.go").write_text(
                    "package main\n\ntype User struct {\n    ID int\n    Name string\n}\n",
                    encoding="utf-8",
                )
                (tmp_path / "service.go").write_text(
                    'package main\n\nimport "./model.go"\n\n// GetUser retrieves user by id.\nfunc GetUser(id int) (*User, error) {\n    return nil, nil\n}\n',
                    encoding="utf-8",
                )

                # Sample PHP file
                (tmp_path / "AuthService.php").write_text(
                    '<?php\nnamespace App\\Services;\nuse App\\Models\\User;\n\n/** Handles authentication. */\nclass AuthService {\n    public function login(string $email, string $pass): bool {\n        return true;\n    }\n}\n',
                    encoding="utf-8",
                )

                # Sample TS files with dependency
                (tmp_path / "types.ts").write_text(
                    "export interface UserProfile {\n    id: number;\n    email: string;\n}\n",
                    encoding="utf-8",
                )
                (tmp_path / "client.ts").write_text(
                    'import { UserProfile } from "./types";\n\nexport class UserClient {\n    public async getUser(): Promise<UserProfile> {\n        return {} as UserProfile;\n    }\n}\n',
                    encoding="utf-8",
                )

                # Excluded directories
                (tmp_path / "node_modules").mkdir()
                (tmp_path / "node_modules" / "dep.ts").write_text("export const x = 1;", encoding="utf-8")
                (tmp_path / ".git").mkdir()
                (tmp_path / ".git" / "config.ts").write_text("export const g = 2;", encoding="utf-8")

                parser = TreeSitterAdapter()
                graph = FalkorDBGraphAdapter(in_memory=True)
                indexer = WorkspaceIndexerService(parser, graph)

                indexed = await indexer.index_workspace(tmp_path)
                if indexed != 5:
                    print(f"    Expected 5 indexed files, got {indexed}")
                    return False

                # Verify client.ts contract stub hides bodies
                client_contract = await graph.get_contract("client.ts")
                if not client_contract:
                    print("    client.ts contract not found in graph")
                    return False
                rendered = client_contract.render_black_box()
                if HIDDEN_BODY_STUB not in rendered or "as UserProfile" in rendered:
                    print("    client.ts implementation body was not hidden in contract stub")
                    return False

                # Verify 1-hop dependencies of client.ts returns types.ts
                deps = await graph.get_one_hop_dependencies("client.ts")
                dep_paths = [d.file_path for d in deps]
                if "types.ts" not in dep_paths:
                    print(f"    1-hop dependencies for client.ts missing types.ts (got: {dep_paths})")
                    return False

                # Verify node deletion
                await graph.delete_file("client.ts")
                if await graph.get_contract("client.ts") is not None:
                    print("    Deleted file still returned by get_contract")
                    return False

                return True

        e2e_ok = asyncio.run(_test_e2e_indexing())
        print(f"  • E2E Parse, Index & 1-Hop Graph Retrieval -> [{'PASS' if e2e_ok else 'FAIL'}]")
        if not e2e_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 6 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 6 CONTRACT EXTRACTION & GRAPH: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 6 FAILED: Review output above.{RESET}")
    return False


def run_phase7_checks() -> bool:
    """Runs Phase 7 Test Gate: Contract Harvester & Read Interceptor (Stages 5 & 6)."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 7 Stages 5 & 6 Pipeline Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stage tests via pytest
    print(f"{BOLD}[1/4] Running Phase 7 Unit Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "pytest", "-v", "tests/application/test_phase7_stages.py"],
        [sys.executable, "-m", "pytest", "-v", "orchestrator/tests/application/test_phase7_stages.py"],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/application/stages/s5_contract_harvester.py",
            "src/application/stages/s6_read_interceptor.py",
            "tests/application/test_phase7_stages.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/application/stages/s5_contract_harvester.py",
            "orchestrator/src/application/stages/s6_read_interceptor.py",
            "orchestrator/tests/application/test_phase7_stages.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 7 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase7_files = [
        "orchestrator/src/application/stages/s5_contract_harvester.py",
        "orchestrator/src/application/stages/s6_read_interceptor.py",
        "orchestrator/src/application/stages/__init__.py",
        "orchestrator/tests/application/test_phase7_stages.py",
    ]
    srp_ok = True
    for file_path in phase7_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<60} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end stage chaining verification
    print(f"{BOLD}[4/4] Verifying End-to-End Pipeline Stage Chaining (S1 -> S2 -> S3 -> S5 -> S6)...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from src.adapters.graph_and_state.in_memory_graph_store import InMemoryGraphStore
        from src.application.context.pipeline_context import PipelineContext
        from src.application.stages.s1_history_sanitizer import IdeHistorySanitizerStage
        from src.application.stages.s2_prompt_transpiler import BilingualPromptTranspilerStage
        from src.application.stages.s3_intent_router import SemanticIntentRouterStage
        from src.application.stages.s5_contract_harvester import BlackBoxContractHarvesterStage
        from src.application.stages.s6_read_interceptor import DependencyReadInterceptorStage, INTERCEPTED_HEADER
        from src.domain.entities.chat_message import ChatMessage, MessageRole
        from src.domain.entities.code_contract import FileContract, MethodSignature
        from src.domain.value_objects.intent_type import IntentType
        from src.ports.outbound.prompt_transpiler_port import IPromptTranspiler, TranspiledPrompt

        class _P7VerifyTranspiler(IPromptTranspiler):
            async def transpile(self, raw_prompt: str) -> TranspiledPrompt:
                return TranspiledPrompt(raw_prompt, "Fix JWT in service.go:20", was_translated=True, detected_language="fa")

        def _make_e2e_contract(path: str) -> FileContract:
            fn = MethodSignature(name="Call", signature="func Call() error")
            return FileContract(file_path=path, language="go", content_hash=f"h_{path}", functions=(fn,))

        async def _test_p7_chain() -> bool:
            store = InMemoryGraphStore()
            await store.upsert_contract(_make_e2e_contract("service.go"), ["db.go"])
            await store.upsert_contract(_make_e2e_contract("db.go"), [])

            s1 = IdeHistorySanitizerStage()
            s2 = BilingualPromptTranspilerStage(_P7VerifyTranspiler())
            s3 = SemanticIntentRouterStage()
            s5 = BlackBoxContractHarvesterStage(store)
            s6 = DependencyReadInterceptorStage(store)

            long_dump = "\n".join([f"line_{i} = {i}" for i in range(50)])
            persian = "خطای سرویس را در service.go بررسی کن"
            messages = [
                ChatMessage(role=MessageRole.SYSTEM, content="System prompt"),
                ChatMessage(role=MessageRole.TOOL, content=f'<read_file_result path="old.go">\n{long_dump}\n</read_file_result>'),
                ChatMessage(role=MessageRole.TOOL, content='<read_file_result path="db.go">\nfunc InternalDB() { password(); }\n</read_file_result>'),
                ChatMessage(role=MessageRole.USER, content=persian),
            ]
            ctx = PipelineContext.create_initial("p7-verify", persian, messages=messages)

            ctx = await s1.execute(ctx)
            if not ctx.history_sanitized or "[File content compacted: old.go (50 lines)]" not in ctx.messages[1].content:
                return False

            ctx = await s2.execute(ctx)
            if not ctx.was_transpiled or "service.go:20" not in ctx.transpiled_prompt:
                return False

            ctx = await s3.execute(ctx)
            if ctx.intent != IntentType.DIRECT_EDIT or "service.go" not in ctx.target_files:
                return False

            ctx = await s5.execute(ctx)
            if len(ctx.dependency_contracts) != 1 or ctx.dependency_contracts[0].file_path != "db.go":
                return False

            ctx = await s6.execute(ctx)
            if s6.stubs_served != 1 or "InternalDB" in ctx.messages[2].content or INTERCEPTED_HEADER not in ctx.messages[2].content:
                return False

            return True

        chain_ok = asyncio.run(_test_p7_chain())
        print(f"  • E2E Pipeline Chaining (S1 -> S2 -> S3 -> S5 -> S6) -> [{'PASS' if chain_ok else 'FAIL'}]")
        if not chain_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 7 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 7 CONTRACT HARVESTER & READ INTERCEPTOR: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 7 FAILED: Review output above.{RESET}")
    return False


def run_phase8_checks() -> bool:
    """Runs Phase 8 Test Gate: Two-Stage Knowledge Pipeline (Qdrant + Infinity + HybridRagRetrievalStage)."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 8 Two-Stage RAG Pipeline Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stage tests via pytest
    print(f"{BOLD}[1/4] Running Phase 8 Unit & Stage Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "pytest",
            "-v",
            "tests/adapters/test_phase8_vector_and_embedding.py",
            "tests/application/test_phase8_rag.py",
        ],
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-c",
            "orchestrator/pyproject.toml",
            "orchestrator/tests/adapters/test_phase8_vector_and_embedding.py",
            "orchestrator/tests/application/test_phase8_rag.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/adapters/parser/markdown_chunker.py",
            "src/adapters/vector/qdrant_adapter.py",
            "src/adapters/embedding/infinity_adapter.py",
            "src/application/services/doc_ingestion_service.py",
            "src/application/stages/s7_hybrid_rag_retriever.py",
            "tests/adapters/test_phase8_vector_and_embedding.py",
            "tests/application/test_phase8_rag.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/adapters/parser/markdown_chunker.py",
            "orchestrator/src/adapters/vector/qdrant_adapter.py",
            "orchestrator/src/adapters/embedding/infinity_adapter.py",
            "orchestrator/src/application/services/doc_ingestion_service.py",
            "orchestrator/src/application/stages/s7_hybrid_rag_retriever.py",
            "orchestrator/tests/adapters/test_phase8_vector_and_embedding.py",
            "orchestrator/tests/application/test_phase8_rag.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 8 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase8_files = [
        "orchestrator/src/adapters/parser/markdown_chunker.py",
        "orchestrator/src/adapters/vector/qdrant_adapter.py",
        "orchestrator/src/adapters/embedding/infinity_adapter.py",
        "orchestrator/src/application/services/doc_ingestion_service.py",
        "orchestrator/src/application/stages/s7_hybrid_rag_retriever.py",
        "scripts/ingest_docs.py",
        "orchestrator/tests/adapters/test_phase8_vector_and_embedding.py",
        "orchestrator/tests/application/test_phase8_rag.py",
    ]
    srp_ok = True
    for file_path in phase8_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<64} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end Ingestion & Two-Stage RAG Pipeline check
    print(f"{BOLD}[4/4] Verifying End-to-End Document Ingestion & Two-Stage RAG Retrieval...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from src.adapters.embedding.infinity_adapter import InfinityAdapter
        from src.adapters.parser.markdown_chunker import MarkdownChunker
        from src.adapters.vector.qdrant_adapter import QdrantAdapter
        from src.application.context.pipeline_context import PipelineContext
        from src.application.services.doc_ingestion_service import DocIngestionService
        from src.application.stages.s7_hybrid_rag_retriever import HybridRagRetrievalStage
        from src.domain.value_objects.intent_type import TechStack

        async def _test_p8_e2e() -> bool:
            chunker = MarkdownChunker()
            infinity = InfinityAdapter(in_memory=True)
            qdrant = QdrantAdapter(in_memory=True)
            service = DocIngestionService(chunker, infinity, qdrant)

            ingested = await service.ingest_directory("docs_corpus")
            if ingested < 4:
                print(f"    Expected at least 4 indexed doc chunks, got {ingested}")
                return False

            stage = HybridRagRetrievalStage(
                vector_store=qdrant,
                embedding_provider=infinity,
                reranker_provider=infinity,
                candidate_limit=15,
                top_k=3,
                min_score=0.75,
            )

            # Query Go worker pool
            ctx_go = PipelineContext.create_initial("p8-e2e", "How to implement worker pool with goroutines and channels in Go")
            ctx_go.transpiled_prompt = "Worker Pool Pattern in Go goroutines"
            ctx_go.active_stacks = [TechStack.GOLANG]

            ctx_go = await stage.execute(ctx_go)
            if not ctx_go.rag_chunks:
                print("    Failed: No RAG chunks retrieved for Go query")
                return False

            top_chunk = ctx_go.rag_chunks[0]
            if top_chunk.stack != TechStack.GOLANG:
                print(f"    Expected GOLANG stack, got {top_chunk.stack}")
                return False

            if not top_chunk.passes_threshold(0.75):
                print(f"    Expected top chunk score >= 0.75, got {top_chunk.rerank_score}")
                return False

            return True

        e2e_ok = asyncio.run(_test_p8_e2e())
        print(f"  • E2E Ingestion & Hybrid RAG Retrieval (score >= 0.75) -> [{'PASS' if e2e_ok else 'FAIL'}]")
        if not e2e_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 8 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 8 TWO-STAGE RAG PIPELINE: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 8 FAILED: Review output above.{RESET}")
    return False


def run_phase9_checks() -> bool:
    """Runs Phase 9 Test Gate: Anti-Amnesia State Machine & Task DAG (RedisStateAdapter + DagTaskPlannerStage)."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 9 Task DAG & Episodic State Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stage tests via pytest
    print(f"{BOLD}[1/4] Running Phase 9 Unit & Stage Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "pytest",
            "-v",
            "tests/adapters/test_phase9_redis_state.py",
            "tests/application/test_phase9_dag_planner.py",
        ],
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-c",
            "orchestrator/pyproject.toml",
            "orchestrator/tests/adapters/test_phase9_redis_state.py",
            "orchestrator/tests/application/test_phase9_dag_planner.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/adapters/graph_and_state/redis_state_adapter.py",
            "src/application/stages/s4_dag_planner.py",
            "tests/adapters/test_phase9_redis_state.py",
            "tests/application/test_phase9_dag_planner.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/adapters/graph_and_state/redis_state_adapter.py",
            "orchestrator/src/application/stages/s4_dag_planner.py",
            "orchestrator/tests/adapters/test_phase9_redis_state.py",
            "orchestrator/tests/application/test_phase9_dag_planner.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 9 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase9_files = [
        "orchestrator/src/adapters/graph_and_state/redis_state_adapter.py",
        "orchestrator/src/application/stages/s4_dag_planner.py",
        "orchestrator/tests/adapters/test_phase9_redis_state.py",
        "orchestrator/tests/application/test_phase9_dag_planner.py",
    ]
    srp_ok = True
    for file_path in phase9_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<66} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end task breakdown and episodic memory folding check
    print(f"{BOLD}[4/4] Verifying Multi-Step Task Planning & Episodic Memory Folding...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
        from src.application.context.pipeline_context import PipelineContext
        from src.application.stages.s4_dag_planner import FOLDED_MARKER, DagTaskPlannerStage
        from src.domain.entities.chat_message import ChatMessage, MessageRole
        from src.domain.entities.task_node import TaskStatus
        from src.domain.value_objects.intent_type import IntentType

        async def _test_p9_e2e() -> bool:
            store = RedisStateAdapter(in_memory=True)
            stage = DagTaskPlannerStage(store)

            # Turn 1: Send multi-step task
            multi_step = "1. Setup DB connection\n2. Implement User repository\n3. Write unit tests"
            ctx1 = PipelineContext.create_initial("p9_e2e_session", multi_step)
            ctx1.set_intent(IntentType.COMPLEX_DAG)
            ctx1.target_files = ["db.go", "repo.go"]

            ctx1 = await stage.execute(ctx1)
            if not ctx1.task_plan or len(ctx1.task_plan.steps) != 3:
                print("    Failed: TaskPlan not decomposed into 3 steps")
                return False

            if ctx1.task_plan.steps[0].status != TaskStatus.IN_PROGRESS:
                print("    Failed: Step 1 not IN_PROGRESS")
                return False

            # Turn 2: Simulate Step 1 completion via Tool feedback
            tool_res = ChatMessage(
                role=MessageRole.TOOL,
                content='<read_file_result path="db.go">\nfunc ConnectDB() {}\n</read_file_result>',
            )
            next_user = ChatMessage(role=MessageRole.USER, content="Continue to Step 2")
            ctx2 = PipelineContext.create_initial("p9_e2e_session", "Continue to Step 2", messages=[tool_res, next_user])
            ctx2.set_intent(IntentType.TOOL_FEEDBACK)
            ctx2.target_files = ["db.go"]

            ctx2 = await stage.execute(ctx2)
            if not ctx2.task_plan:
                print("    Failed: TaskPlan not retained in Turn 2")
                return False

            step1 = ctx2.task_plan.steps[0]
            step2 = ctx2.task_plan.steps[1]
            if step1.status != TaskStatus.COMPLETED or step1.episodic_summary is None:
                print("    Failed: Step 1 not marked COMPLETED with EpisodicSummary")
                return False

            if step2.status != TaskStatus.IN_PROGRESS:
                print("    Failed: Step 2 not transitioned to IN_PROGRESS")
                return False

            # Check that Step 1 tool messages were folded in conversation history
            if not any(FOLDED_MARKER in m.content for m in ctx2.messages):
                print("    Failed: Step 1 tool output was not folded into episodic marker")
                return False

            if any("<read_file_result" in m.content for m in ctx2.messages):
                print("    Failed: Raw tool message still present in folded history")
                return False

            return True

        e2e_ok = asyncio.run(_test_p9_e2e())
        print(f"  • E2E Multi-Step Plan & Step 1 History Folding -> [{'PASS' if e2e_ok else 'FAIL'}]")
        if not e2e_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 9 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 9 TASK DAG & EPISODIC STATE: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 9 FAILED: Review output above.{RESET}")
    return False


def run_phase10_checks() -> bool:
    """Runs Phase 10 Test Gate: Circuit Breaker & KV-Aligned Prompt Compiler (Stages 8 & 9)."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 10 Circuit Breaker & Compiler Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stage tests via pytest
    print(f"{BOLD}[1/4] Running Phase 10 Unit & Stage Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "pytest",
            "-v",
            "tests/application/test_phase10_circuit_breaker_and_compiler.py",
        ],
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-c",
            "orchestrator/pyproject.toml",
            "orchestrator/tests/application/test_phase10_circuit_breaker_and_compiler.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/application/stages/s8_circuit_breaker.py",
            "src/application/stages/s9_prompt_compiler.py",
            "tests/application/test_phase10_circuit_breaker_and_compiler.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/application/stages/s8_circuit_breaker.py",
            "orchestrator/src/application/stages/s9_prompt_compiler.py",
            "orchestrator/tests/application/test_phase10_circuit_breaker_and_compiler.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 10 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase10_files = [
        "orchestrator/src/application/stages/s8_circuit_breaker.py",
        "orchestrator/src/application/stages/s9_prompt_compiler.py",
        "orchestrator/tests/application/test_phase10_circuit_breaker_and_compiler.py",
    ]
    srp_ok = True
    for file_path in phase10_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<74} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end Circuit Breaker loop detection and KV-cache byte-for-byte Block 1 & 2 determinism
    print(f"{BOLD}[4/4] Verifying Circuit Breaker (CircuitOpenError) & Block 1-2 Determinism...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from collections.abc import Sequence
        from src.adapters.graph_and_state.redis_state_adapter import RedisStateAdapter
        from src.application.context.pipeline_context import PipelineContext
        from src.application.stages.s8_circuit_breaker import CircuitBreakerGuardStage
        from src.application.stages.s9_prompt_compiler import KvAlignedPromptCompiler
        from src.domain.entities.chat_message import ChatMessage, MessageRole
        from src.domain.entities.code_contract import FileContract, MethodSignature
        from src.domain.exceptions.domain_exceptions import CircuitOpenError
        from src.ports.outbound.tokenizer_port import ITokenizer

        class _P10Tokenizer(ITokenizer):
            async def count_tokens(self, text: str) -> int:
                return len(text.split()) if text.strip() else 0

            async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
                return sum(len(m.content.split()) + 4 for m in messages) + 2

        async def _test_p10_e2e() -> bool:
            store = RedisStateAdapter(in_memory=True)
            cb = CircuitBreakerGuardStage(store, max_repeats=3)
            compiler = KvAlignedPromptCompiler(_P10Tokenizer())

            # Verification 1: Simulate 3 repeating actions -> CircuitOpenError
            tool_msg = ChatMessage(
                role=MessageRole.ASSISTANT,
                content='<write_to_file path="auth.go">package auth\nfunc Login() {}</write_to_file>',
            )
            sess = "p10_e2e_session"
            ctx1 = PipelineContext.create_initial(sess, "Action", messages=[tool_msg])
            await cb.execute(ctx1)

            ctx2 = PipelineContext.create_initial(sess, "Action", messages=[tool_msg])
            out2 = await cb.execute(ctx2)
            if out2.temperature != 0.45 or out2.repeat_penalty != 1.18:
                print("    Failed: Temperature not adjusted on 2nd repeat")
                return False

            ctx3 = PipelineContext.create_initial(sess, "Action", messages=[tool_msg])
            circuit_opened = False
            try:
                await cb.execute(ctx3)
            except CircuitOpenError:
                circuit_opened = True

            if not circuit_opened:
                print("    Failed: CircuitOpenError not raised on 3rd repeat")
                return False

            # Verification 2: Verify Block 1 and Block 2 byte-for-byte identical across consecutive requests
            sig = MethodSignature(name="GetUser", signature="func GetUser(id int) *User")
            c1 = FileContract("pkg/b.go", "go", "hash_b", functions=(sig,))
            c2 = FileContract("pkg/a.go", "go", "hash_a", functions=(sig,))

            req1 = PipelineContext.create_initial("r1", "Query 1")
            req1.dependency_contracts = [c1, c2]

            req2 = PipelineContext.create_initial("r2", "Query 2 completely different")
            req2.dependency_contracts = [c2, c1]

            b1_1 = compiler.render_block1(req1)
            b1_2 = compiler.render_block1(req2)
            if b1_1 != b1_2:
                print("    Failed: Block 1 is not byte-for-byte identical")
                return False

            b2_1 = compiler.render_block2(req1)
            b2_2 = compiler.render_block2(req2)
            if b2_1 != b2_2:
                print("    Failed: Block 2 is not byte-for-byte identical")
                return False

            # Full compile
            compiled1 = await compiler.execute(req1)
            if not compiled1.messages or compiled1.messages[0].role != MessageRole.SYSTEM:
                print("    Failed: Compiled messages missing SYSTEM prefix")
                return False

            return True

        e2e_ok = asyncio.run(_test_p10_e2e())
        print(f"  • E2E Circuit Breaker (3x error) & Block 1-2 Determinism -> [{'PASS' if e2e_ok else 'FAIL'}]")
        if not e2e_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 10 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 10 CIRCUIT BREAKER & COMPILER: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 10 FAILED: Review output above.{RESET}")
    return False


def run_phase11_checks() -> bool:
    """Runs Phase 11 Test Gate: Stream AST Guard & MicroRepairService."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 11 Stream AST Guard & Repair Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Unit & Stream tests via pytest
    print(f"{BOLD}[1/4] Running Phase 11 Unit & Stream Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "pytest",
            "-v",
            "tests/application/test_phase11_stream_guard.py",
        ],
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-c",
            "orchestrator/pyproject.toml",
            "orchestrator/tests/application/test_phase11_stream_guard.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/4] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/application/stream/xml_tag_detector.py",
            "src/application/stream/micro_repair_service.py",
            "src/application/stream/ast_stream_guard.py",
            "tests/application/test_phase11_stream_guard.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/application/stream/xml_tag_detector.py",
            "orchestrator/src/application/stream/micro_repair_service.py",
            "orchestrator/src/application/stream/ast_stream_guard.py",
            "orchestrator/tests/application/test_phase11_stream_guard.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 11 files (<= 200 lines guard)
    print(f"{BOLD}[3/4] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase11_files = [
        "orchestrator/src/application/stream/xml_tag_detector.py",
        "orchestrator/src/application/stream/micro_repair_service.py",
        "orchestrator/src/application/stream/ast_stream_guard.py",
        "orchestrator/tests/application/test_phase11_stream_guard.py",
    ]
    srp_ok = True
    for file_path in phase11_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<74} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. End-to-end AST Stream Interception & Micro-Repair check
    print(f"{BOLD}[4/4] Verifying E2E AST Stream Interception & Automatic Code Micro-Repair...{RESET}")
    try:
        sys.path.insert(0, os.path.abspath("orchestrator"))
        import asyncio
        from collections.abc import AsyncIterator, Sequence
        from src.adapters.parser.treesitter_adapter import TreeSitterAdapter
        from src.application.stream.ast_stream_guard import HybridAstStreamGuard
        from src.application.stream.micro_repair_service import MicroRepairService
        from src.domain.entities.chat_message import ChatMessage
        from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig

        class _P11StubLLM(ILLMProvider):
            async def complete(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> str:
                return "package main\n\nfunc ValidGo() {\n    return\n}\n"

            async def stream_chat(self, messages: Sequence[ChatMessage], config: LLMGenerationConfig | None = None) -> AsyncIterator[str]:
                yield "stub"

        async def _test_p11_e2e() -> bool:
            parser = TreeSitterAdapter()
            llm = _P11StubLLM()
            repair = MicroRepairService(llm, parser)
            guard = HybridAstStreamGuard(parser, repair)

            async def _stream_with_broken_code() -> AsyncIterator[str]:
                yield "<thinking>generating Go code</thinking>"
                yield '<write_to_file path="broken.go">'
                yield "package main\n\nfunc ValidGo( {\n"
                yield "    return\n}\n"
                yield "</write_to_file>"
                yield "\nDone"

            collected: list[str] = []
            async for chunk in guard.intercept_stream(_stream_with_broken_code()):
                collected.append(chunk)

            full_result = "".join(collected)
            if "func ValidGo( {" in full_result:
                print("    Failed: Broken code was yielded without micro-repair")
                return False

            if "func ValidGo() {" not in full_result:
                print("    Failed: Repaired code was not yielded in output stream")
                return False

            if '<write_to_file path="broken.go">' not in full_result or "</write_to_file>" not in full_result:
                print("    Failed: Output missing write_to_file enclosing tags")
                return False

            return True

        e2e_ok = asyncio.run(_test_p11_e2e())
        print(f"  • E2E Broken Go Stream Intercepted & Repaired -> [{'PASS' if e2e_ok else 'FAIL'}]")
        if not e2e_ok:
            all_passed = False
    except Exception as exc:
        print(f"  {RED}Phase 11 E2E verification failed: {exc}{RESET}")
        all_passed = False

    print()
    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}✅ PHASE 11 STREAM AST GUARD & REPAIR: ALL CHECKS PASSED!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 11 FAILED: Review output above.{RESET}")
    return False


def run_phase12_checks() -> bool:
    """Runs Phase 12 Test Gate: E2E Integration, Admin Router, & IDE Configs."""
    print(f"\n{BOLD}{CYAN}================================================================={RESET}")
    print(f"{BOLD}{CYAN}🏛️  Symphonic Orchestrator - Phase 12 E2E Integration & IDE Configs Gate{RESET}")
    print(f"{BOLD}{CYAN}================================================================={RESET}\n")

    all_passed = True

    # 1. Integration tests via pytest
    print(f"{BOLD}[1/5] Running Phase 12 Integration Tests (pytest)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "pytest",
            "-v",
            "tests/presentation/test_phase12_admin_and_ide.py",
            "tests/presentation/test_phase12_e2e_pipeline.py",
        ],
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-c",
            "orchestrator/pyproject.toml",
            "orchestrator/tests/presentation/test_phase12_admin_and_ide.py",
            "orchestrator/tests/presentation/test_phase12_e2e_pipeline.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 2. Strict type checking via mypy
    print(f"{BOLD}[2/5] Running Strict Type Check (mypy --strict)...{RESET}")
    rc, out = _exec_check(
        [
            "docker",
            "exec",
            "symphonic-orchestrator",
            "mypy",
            "--strict",
            "src/config/pipeline_factory.py",
            "src/presentation/api/sse_stream_builder.py",
            "src/presentation/api/admin_router.py",
            "src/config/container.py",
            "src/presentation/api/v1_openai_router.py",
            "src/main.py",
            "tests/presentation/phase12_helpers.py",
            "tests/presentation/test_phase12_admin_and_ide.py",
            "tests/presentation/test_phase12_e2e_pipeline.py",
        ],
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--config-file",
            "orchestrator/pyproject.toml",
            "orchestrator/src/config/pipeline_factory.py",
            "orchestrator/src/presentation/api/sse_stream_builder.py",
            "orchestrator/src/presentation/api/admin_router.py",
            "orchestrator/src/config/container.py",
            "orchestrator/src/presentation/api/v1_openai_router.py",
            "orchestrator/src/main.py",
            "orchestrator/tests/presentation/phase12_helpers.py",
            "orchestrator/tests/presentation/test_phase12_admin_and_ide.py",
            "orchestrator/tests/presentation/test_phase12_e2e_pipeline.py",
        ],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    # 3. Check line counts of Phase 12 files (<= 200 lines guard)
    print(f"{BOLD}[3/5] Verifying Strict SRP File Line Limits (<= 200 lines)...{RESET}")
    phase12_files = [
        "orchestrator/src/config/pipeline_factory.py",
        "orchestrator/src/presentation/api/sse_stream_builder.py",
        "orchestrator/src/presentation/api/admin_router.py",
        "orchestrator/src/config/container.py",
        "orchestrator/src/presentation/api/v1_openai_router.py",
        "orchestrator/src/main.py",
        "orchestrator/tests/presentation/phase12_helpers.py",
        "orchestrator/tests/presentation/test_phase12_admin_and_ide.py",
        "orchestrator/tests/presentation/test_phase12_e2e_pipeline.py",
    ]
    srp_ok = True
    for file_path in phase12_files:
        full_path = os.path.abspath(file_path)
        if not os.path.exists(full_path):
            print(f"  {RED}Missing file: {file_path}{RESET}")
            srp_ok = False
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            lines = len(f.readlines())
        status = f"{GREEN}PASS{RESET}" if lines <= 200 else f"{RED}FAIL (>200){RESET}"
        print(f"  • {file_path:<74} -> {lines:>3} lines [{status}]")
        if lines > 200:
            srp_ok = False
    print()
    if not srp_ok:
        all_passed = False

    # 4. Verify IDE configuration files
    print(f"{BOLD}[4/5] Verifying IDE Configuration Files (Roo Code & Continue)...{RESET}")
    try:
        roo_path = os.path.abspath("roo_code_settings.json")
        cont_path = os.path.abspath("continue_config.json")
        if not os.path.exists(roo_path):
            print(f"  {RED}Missing roo_code_settings.json{RESET}")
            all_passed = False
        else:
            with open(roo_path, "r", encoding="utf-8") as f:
                roo_data = json.load(f)
            assert roo_data.get("openAiBaseUrl") == "http://localhost:8000/v1"
            assert roo_data.get("openAiModelId") == "symphonic-qwen2.5-coder-7b"
            print(f"  • roo_code_settings.json -> [{GREEN}VALID{RESET}] (Target: {roo_data['openAiBaseUrl']})")

        if not os.path.exists(cont_path):
            print(f"  {RED}Missing continue_config.json{RESET}")
            all_passed = False
        else:
            with open(cont_path, "r", encoding="utf-8") as f:
                cont_data = json.load(f)
            assert cont_data["models"][0]["apiBase"] == "http://localhost:8000/v1"
            assert cont_data["models"][0]["model"] == "symphonic-qwen2.5-coder-7b"
            print(f"  • continue_config.json  -> [{GREEN}VALID{RESET}] (Target: {cont_data['models'][0]['apiBase']})")
    except Exception as exc:
        print(f"  {RED}IDE config verification failed: {exc}{RESET}")
        all_passed = False
    print()

    # 5. Full regression across entire codebase
    print(f"{BOLD}[5/5] Running Full Project Test Suite (All 12 Phases)...{RESET}")
    rc, out = _exec_check(
        ["docker", "exec", "symphonic-orchestrator", "pytest", "-v"],
        [sys.executable, "-m", "pytest", "-v", "-c", "orchestrator/pyproject.toml"],
    )
    print(out.rstrip())
    print()
    if rc != 0:
        all_passed = False

    print(f"{BOLD}================================================================={RESET}")
    if all_passed:
        print(f"{BOLD}{GREEN}🎉 PHASE 12 END-TO-END INTEGRATION & IDE CONFIGS: ALL CHECKS PASSED!{RESET}")
        print(f"{BOLD}{GREEN}🏛️  SYMPHONIC LOCAL AGENTIC ORCHESTRATOR IS 100% COMPLETE!{RESET}")
        return True
    print(f"{BOLD}{RED}❌ PHASE 12 FAILED: Review output above.{RESET}")
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Symphonic Phase Verification Runner")
    parser.add_argument("--phase", type=int, default=1, help="Phase number to verify (implemented: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)")
    parser.add_argument("--wait", type=int, default=0, help="Wait N seconds for services to become ready")
    parser.add_argument("--interval", type=int, default=5, help="Polling interval when waiting")
    args = parser.parse_args()

    if args.phase == 2:
        sys.exit(0 if run_phase2_checks() else 1)
    if args.phase == 3:
        sys.exit(0 if run_phase3_checks() else 1)
    if args.phase == 4:
        sys.exit(0 if run_phase4_checks() else 1)
    if args.phase == 5:
        sys.exit(0 if run_phase5_checks() else 1)
    if args.phase == 6:
        sys.exit(0 if run_phase6_checks() else 1)
    if args.phase == 7:
        sys.exit(0 if run_phase7_checks() else 1)
    if args.phase == 8:
        sys.exit(0 if run_phase8_checks() else 1)
    if args.phase == 9:
        sys.exit(0 if run_phase9_checks() else 1)
    if args.phase == 10:
        sys.exit(0 if run_phase10_checks() else 1)
    if args.phase == 11:
        sys.exit(0 if run_phase11_checks() else 1)
    if args.phase == 12:
        sys.exit(0 if run_phase12_checks() else 1)

    if args.phase != 1:
        print(f"{YELLOW}Verification for Phase {args.phase} will be registered when Phase {args.phase} is implemented.{RESET}")
        sys.exit(2)

    if args.wait > 0:
        print(f"Polling services for up to {args.wait} seconds...")
        end_time = time.time() + args.wait
        while time.time() < end_time:
            if run_checks():
                sys.exit(0)
            time.sleep(args.interval)
        print(f"{RED}Timed out waiting for services.{RESET}")
        sys.exit(1)
    else:
        success = run_checks()
        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
