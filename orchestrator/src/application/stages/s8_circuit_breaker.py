"""Stage 8: Circuit Breaker Guard Stage for loop detection and retry breaking."""

from __future__ import annotations

import logging
import re
from typing import Any

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import CircuitOpenError
from src.domain.value_objects.action_fingerprint import ActionFingerprint
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.state_store_port import IStateStore
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)

_TOOL_TAG_RE = re.compile(
    r"<([a-z_]+)(?:\s+[^>]*path=\"([^\"]+)\"[^>]*)?>(.*?)(?:</\1>|$)",
    re.DOTALL | re.IGNORECASE,
)
LOOP_WARNING_MSG = (
    "[SYSTEM INTERVENTION: LOOP DETECTED] You executed the exact same action twice. "
    "Adjust strategy and parameters to break the repetition."
)


class CircuitBreakerGuardStage(IPipelineStage):
    """Stage 8: Monitors tool action repetition, modifies temperature, or raises CircuitOpenError."""

    def __init__(
        self,
        state_store: IStateStore,
        telemetry_sink: ITelemetrySink | None = None,
        max_repeats: int = 3,
    ) -> None:
        self._state_store = state_store
        self._telemetry_sink = telemetry_sink
        self._max_repeats = max_repeats

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage."""
        return "Stage 8: CircuitBreaker"

    async def execute(self, context: ContextT) -> ContextT:
        """Evaluates latest action fingerprint, intervenes on 2nd repeat, halts on 3rd."""
        fingerprint = self._extract_fingerprint(context)
        if fingerprint is None:
            return context

        count = await self._state_store.increment_action_count(context.session_id, fingerprint)

        if count >= self._max_repeats:
            await self._emit_telemetry(context.session_id, "CIRCUIT_BREAKER_TRIGGERED", fingerprint, count)
            raise CircuitOpenError(fingerprint=fingerprint.digest, repeat_count=count)

        if count == 2:
            context.temperature = 0.45
            context.repeat_penalty = 1.18
            context.messages.append(ChatMessage(role=MessageRole.SYSTEM, content=LOOP_WARNING_MSG))
            await self._emit_telemetry(context.session_id, "CIRCUIT_BREAKER_WARNING", fingerprint, count)
            logger.warning(
                "Circuit breaker warning (count=2) for %s; adjusted temperature=0.45",
                fingerprint.short(),
            )

        return context

    def _extract_fingerprint(self, context: ContextT) -> ActionFingerprint | None:
        """Extracts ActionFingerprint from recent tool messages or XML tags."""
        for msg in reversed(context.messages):
            if msg.openai_tool_calls:
                tc0 = msg.openai_tool_calls[0]
                raw_fn = tc0.get("function")
                fn = raw_fn if isinstance(raw_fn, dict) else {}
                tool_name = str(fn.get("name", "tool_call"))
                raw_args = str(fn.get("arguments", ""))
                target = context.target_files[0] if context.target_files else tool_name
                return ActionFingerprint.from_action(
                    tool_name=tool_name,
                    target_file=target,
                    raw_content=raw_args,
                )

            if msg.tool_calls:
                tc = msg.tool_calls[0]
                tool_name = tc.tag_name
                target = tc.target_path or (context.target_files[0] if context.target_files else "")
                content = tc.raw_body
                return ActionFingerprint.from_action(
                    tool_name=tool_name,
                    target_file=target,
                    raw_content=content,
                )

            match = _TOOL_TAG_RE.search(msg.content)
            if match:
                tool_name = match.group(1).strip()
                target_file = match.group(2) or (context.target_files[0] if context.target_files else "")
                raw_content = match.group(3).strip()
                return ActionFingerprint.from_action(
                    tool_name=tool_name,
                    target_file=target_file,
                    raw_content=raw_content,
                )

            if msg.role == MessageRole.TOOL:
                target = context.target_files[0] if context.target_files else "tool_output"
                return ActionFingerprint.from_action(
                    tool_name="tool_output",
                    target_file=target,
                    raw_content=msg.content,
                )

        return None

    async def _emit_telemetry(
        self,
        session_id: str,
        event_type: str,
        fp: ActionFingerprint,
        count: int,
    ) -> None:
        if self._telemetry_sink is not None:
            await self._telemetry_sink.emit(
                TelemetryEvent(
                    event_type=event_type,
                    session_id=session_id,
                    stage_name=self.stage_name,
                    payload={
                        "fingerprint": fp.digest,
                        "tool_name": fp.tool_name,
                        "repeat_count": count,
                    },
                )
            )
