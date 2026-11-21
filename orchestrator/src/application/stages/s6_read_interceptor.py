"""Stage 6: Dependency Read Interceptor Stage."""

from __future__ import annotations

import logging
import re
from collections.abc import Sequence
from typing import Any

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import FileContract
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.graph_store_port import IGraphStore
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)
INTERCEPTED_HEADER: str = "// [INTERCEPTED DEPENDENCY READ - IMPLEMENTATION HIDDEN]"

_READ_BLOCK_RE = re.compile(
    r"<(?P<tag>read_file_result|read_file|tool_result)(?P<attrs>\s+[^>]*?)?>(?P<body>.*?)</(?P=tag)>",
    re.DOTALL | re.IGNORECASE,
)
_ATTR_PATH_RE = re.compile(r'path=["\'](?P<path>[^"\']+)["\']', re.IGNORECASE)
_PATH_TAG_RE = re.compile(r"<path>\s*(.*?)\s*</path>", re.DOTALL | re.IGNORECASE)


def _normalize_path(path: str) -> str:
    p = path.strip().replace("\\", "/").rstrip("/")
    while p.startswith("./"):
        p = p[2:]
    return p


def _is_target_file(file_path: str, target_files: Sequence[str]) -> bool:
    norm_file = _normalize_path(file_path).lower()
    for t in target_files:
        norm_t = _normalize_path(t).lower()
        if norm_t and (norm_file == norm_t or norm_file.endswith("/" + norm_t) or norm_t.endswith("/" + norm_file)):
            return True
    return False


def _find_contract(path: str, contracts: Sequence[FileContract]) -> FileContract | None:
    norm = _normalize_path(path).lower()
    for c in contracts:
        if _normalize_path(c.file_path).lower() == norm:
            return c
    for c in contracts:
        c_norm = _normalize_path(c.file_path).lower()
        if norm.endswith("/" + c_norm) or c_norm.endswith("/" + norm):
            return c
    return None


def _extract_path(attrs: str | None, body: str) -> str | None:
    if attrs:
        m = _ATTR_PATH_RE.search(attrs)
        if m:
            return m.group("path").strip()
    m = _PATH_TAG_RE.search(body)
    return m.group(1).strip() if m else None


class DependencyReadInterceptorStage(IPipelineStage):
    """Stage 6: Dependency Read Interceptor Stage."""

    def __init__(
        self,
        graph_store: IGraphStore | None = None,
        telemetry_sink: ITelemetrySink | None = None,
    ) -> None:
        self._graph_store = graph_store
        self._telemetry_sink = telemetry_sink
        self._stubs_served: int = 0

    @property
    def stage_name(self) -> str:
        return "Stage 6: DependencyReadInterceptor"

    @property
    def stubs_served(self) -> int:
        return self._stubs_served

    async def execute(self, context: ContextT) -> ContextT:
        if not context.messages:
            return context

        raw_contracts: Any = context.dependency_contracts
        contracts_seq: Sequence[FileContract] = (
            list(raw_contracts.values())
            if isinstance(raw_contracts, dict)
            else raw_contracts
        )
        candidates: set[str] = set()
        for msg in context.messages:
            for match in _READ_BLOCK_RE.finditer(msg.content):
                p = _extract_path(match.group("attrs"), match.group("body"))
                if p and not _is_target_file(p, context.target_files):
                    candidates.add(p)
            if msg.role == MessageRole.TOOL and msg.name and not _is_target_file(msg.name, context.target_files):
                candidates.add(msg.name)

        resolved: dict[str, FileContract | None] = {}
        for p in candidates:
            contract = _find_contract(p, contracts_seq)
            if contract is None and self._graph_store is not None:
                try:
                    contract = await self._graph_store.get_contract(p)
                    if contract is None and _normalize_path(p) != p:
                        contract = await self._graph_store.get_contract(_normalize_path(p))
                except Exception as exc:
                    logger.warning("Fallback get_contract failed for '%s': %s", p, exc)
            resolved[p] = contract

        def _get_contract(path: str) -> FileContract | None:
            if path in resolved:
                return resolved[path]
            for k, v in resolved.items():
                if _normalize_path(k).lower() == _normalize_path(path).lower():
                    return v
            return None

        stubs_in_run, new_messages = 0, []
        for msg in context.messages:
            msg_replaced = False

            def _repl(m: re.Match[str]) -> str:
                nonlocal stubs_in_run, msg_replaced
                tag, attrs, body = m.group("tag"), m.group("attrs") or "", m.group("body") or ""
                p = _extract_path(attrs, body)
                if not p or _is_target_file(p, context.target_files):
                    return m.group(0)
                c = _get_contract(p)
                if c is None:
                    return m.group(0)
                stubs_in_run += 1
                msg_replaced = True
                replacement = f"{INTERCEPTED_HEADER}\n{c.render_black_box()}"
                if _ATTR_PATH_RE.search(attrs):
                    return f"<{tag}{attrs}>\n{replacement}\n</{tag}>"
                pm = _PATH_TAG_RE.search(body)
                return f"<{tag}>\n<path>{pm.group(1).strip()}</path>\n{replacement}\n</{tag}>" if pm else f"<{tag}{attrs}>\n{replacement}\n</{tag}>"

            new_content = _READ_BLOCK_RE.sub(_repl, msg.content)
            if msg.role == MessageRole.TOOL and msg.name and not _is_target_file(msg.name, context.target_files):
                if not msg_replaced and not _READ_BLOCK_RE.search(msg.content):
                    c = _get_contract(msg.name)
                    if c is not None:
                        stubs_in_run += 1
                        msg_replaced = True
                        new_content = f"{INTERCEPTED_HEADER}\n{c.render_black_box()}"
            new_messages.append(msg.with_content(new_content) if msg_replaced else msg)

        context.messages = new_messages
        self._stubs_served += stubs_in_run

        if self._telemetry_sink is not None:
            try:
                await self._telemetry_sink.emit(
                    TelemetryEvent(
                        event_type="DEPENDENCY_READ_INTERCEPTED",
                        session_id=context.session_id,
                        stage_name=self.stage_name,
                        payload={"dependency_interceptor": {"active": True, "stubs_served": self._stubs_served, "last_intercepted_count": stubs_in_run}},
                    )
                )
            except Exception as exc:
                logger.warning("Telemetry emission failed in Stage 6: %s", exc)

        return context
