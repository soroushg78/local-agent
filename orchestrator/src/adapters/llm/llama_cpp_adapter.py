"""Llama.cpp HTTP adapter implementing ILLMProvider and ITokenizer outbound ports."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
import json
from typing import Any

import httpx

from src.adapters.telemetry.prompt_trace_logger import append_reasoning, append_tool_calls
from src.domain.entities.chat_message import ChatMessage
from src.ports.outbound.llm_provider_port import LLMGenerationConfig

_CHAT_MESSAGE_OVERHEAD_TOKENS = 4


class LlamaCppAdapter:
    """Adapter for llama-server OpenAI-compatible chat completions and native /tokenize."""

    def __init__(
        self,
        *,
        base_url: str,
        model_name: str,
        timeout_seconds: float = 120.0,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._model_name = model_name
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(
            base_url=self._base_url,
            timeout=httpx.Timeout(timeout_seconds, connect=10.0),
        )

    async def aclose(self) -> None:
        """Closes the underlying HTTP connection pool if owned by this adapter."""
        if self._owns_client:
            await self._client.aclose()

    def _build_payload(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None,
        *,
        stream: bool,
    ) -> dict[str, Any]:
        cfg = config or LLMGenerationConfig()
        payload: dict[str, Any] = {
            "model": self._model_name,
            "messages": [self._serialize_message(m) for m in messages],
            "temperature": cfg.temperature,
            "max_tokens": cfg.max_tokens,
            "repeat_penalty": cfg.repeat_penalty,
            "stream": stream,
        }
        if cfg.stop_sequences:
            payload["stop"] = list(cfg.stop_sequences)
        if cfg.tools:
            payload["tools"] = [dict(t) for t in cfg.tools]
        if cfg.tool_choice is not None:
            payload["tool_choice"] = cfg.tool_choice
        if cfg.json_schema is not None:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "structured_output", "schema": dict(cfg.json_schema)},
            }
        return payload

    @staticmethod
    def _serialize_message(message: ChatMessage) -> dict[str, Any]:
        item: dict[str, Any] = {"role": message.role.value}
        if message.openai_tool_calls:
            item["content"] = message.content or None
            item["tool_calls"] = list(message.openai_tool_calls)
        else:
            item["content"] = message.content
        if message.name:
            item["name"] = message.name
        if message.tool_call_id:
            item["tool_call_id"] = message.tool_call_id
        return item

    async def complete(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> str:
        """Executes a non-streaming completion against llama-server /v1/chat/completions."""
        payload = self._build_payload(messages, config, stream=False)
        response = await self._client.post("/v1/chat/completions", json=payload)
        response.raise_for_status()
        data: dict[str, Any] = response.json()
        choices = data.get("choices") or []
        if not choices:
            return ""
        msg = choices[0].get("message", {})
        reasoning = msg.get("reasoning_content")
        if reasoning:
            append_reasoning(str(reasoning))
        tool_calls = msg.get("tool_calls")
        if isinstance(tool_calls, list) and tool_calls:
            append_tool_calls(tool_calls)
        content = msg.get("content", "") or ""
        return str(content)

    async def stream_chat(
        self,
        messages: Sequence[ChatMessage],
        config: LLMGenerationConfig | None = None,
    ) -> AsyncIterator[str]:
        """Streams content delta chunks from llama-server SSE /v1/chat/completions."""
        payload = self._build_payload(messages, config, stream=True)
        async with self._client.stream("POST", "/v1/chat/completions", json=payload) as response:
            response.raise_for_status()
            async for raw_line in response.aiter_lines():
                line = raw_line.strip()
                if not line or not line.startswith("data:"):
                    continue
                data_str = line[5:].strip()
                if data_str == "[DONE]":
                    break
                delta = self._extract_sse_delta(data_str)
                if delta:
                    yield delta

    @staticmethod
    def _extract_sse_delta(data_str: str) -> str:
        try:
            chunk: dict[str, Any] = json.loads(data_str)
        except json.JSONDecodeError:
            return ""
        choices = chunk.get("choices") or []
        if not choices:
            return ""
        delta = choices[0].get("delta", {})
        reasoning = delta.get("reasoning_content")
        if reasoning:
            append_reasoning(str(reasoning))
        tool_calls = delta.get("tool_calls")
        if isinstance(tool_calls, list) and tool_calls:
            append_tool_calls(tool_calls)
        delta_content = delta.get("content")
        return str(delta_content) if delta_content else ""

    async def count_tokens(self, text: str) -> int:
        """Counts exact tokens using llama-server's native /tokenize endpoint."""
        if not text:
            return 0
        response = await self._client.post(
            "/tokenize",
            json={"content": text, "add_special": False},
        )
        response.raise_for_status()
        data: dict[str, Any] = response.json()
        tokens = data.get("tokens")
        if not isinstance(tokens, list):
            raise RuntimeError(f"Unexpected /tokenize payload from llama-server: {data!r}")
        return len(tokens)

    async def count_messages_tokens(self, messages: Sequence[ChatMessage]) -> int:
        """Computes exact token count across ChatMessages including ChatML framing overhead."""
        total = 0
        for msg in messages:
            total += _CHAT_MESSAGE_OVERHEAD_TOKENS
            total += await self.count_tokens(msg.content)
        return total + 2 if messages else 0
