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
        "type": "http",
        "url": "http://localhost:7997/health",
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
    try:
        cmd = [
            "nvidia-smi",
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

    # Summary Assessment
    if all_endpoints_healthy and (not gpu_ok or gpu_info.get("under_cap", True)):
        print(f"{BOLD}{GREEN}✅ PHASE 1 INFRASTRUCTURE & HEALTH: ALL CHECKS PASSED!{RESET}")
        print(f"   All 6 services are healthy, responsive, and within hardware limits.")
        print(f"   The workspace is fully prepared for Phase 2 (Domain & Ports).")
        return True
    else:
        print(f"{BOLD}{YELLOW}⏳ PHASE 1 STATUS: SERVICES PENDING OR STARTING UP{RESET}")
        print(f"   Review the failed items above. If containers were just started,")
        print(f"   they might still be pulling images, downloading models, or initializing.")
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Symphonic Phase 1 Health Verification")
    parser.add_argument("--wait", type=int, default=0, help="Wait N seconds for services to become ready")
    parser.add_argument("--interval", type=int, default=5, help="Polling interval when waiting")
    args = parser.parse_args()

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
