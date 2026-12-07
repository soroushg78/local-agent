"""SSE streaming and Circuit Breaker response builders for OpenAI API."""

from __future__ import annotations

from collections.abc import AsyncIterator
import time
import uuid

from fastapi.responses import JSONResponse, StreamingResponse

from src.adapters.telemetry.prompt_trace_logger import PromptTraceSession, drain_tool_calls
from src.application.stream.ast_stream_guard import HybridAstStreamGuard
from src.application.stream.tool_call_parser import extract_tool_names, parse_text_tool_calls
from src.domain.entities.chat_message import ChatMessage
from src.ports.outbound.llm_provider_port import ILLMProvider, LLMGenerationConfig
from src.presentation.schemas.openai_DTOs import (
    ChatCompletionChoice,
    ChatCompletionChoiceMessage,
    ChatCompletionChunk,
    ChatCompletionChunkChoice,
    ChatCompletionChunkDelta,
    ChatCompletionResponse,
    ChatCompletionUsage,
)

CIRCUIT_BREAKER_INTERVENTION_TEXT = (
    "<ask_followup_question>\n"
    "<question>I detected repetitive action loops without progress. "
    "How would you like me to proceed?</question>\n"
    "</ask_followup_question>"
)


def build_circuit_breaker_json(model_id: str) -> JSONResponse:
    """Builds an OpenAI-compatible JSON completion response when circuit breaker trips."""
    response_body = ChatCompletionResponse(
        model=model_id,
        choices=[ChatCompletionChoice(message=ChatCompletionChoiceMessage(content=CIRCUIT_BREAKER_INTERVENTION_TEXT))],
        usage=ChatCompletionUsage(prompt_tokens=15, completion_tokens=30, total_tokens=45),
    )
    return JSONResponse(
        content=response_body.model_dump(),
        headers={"X-Symphonic-Circuit-Breaker": "tripped"},
    )


async def _stream_circuit_breaker_generator(model_id: str) -> AsyncIterator[str]:
    completion_id = f"chatcmpl-cb-{uuid.uuid4().hex[:16]}"
    created = int(time.time())
    first_chunk = ChatCompletionChunk(
        id=completion_id,
        created=created,
        model=model_id,
        choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(role="assistant"))],
    )
    yield f"data: {first_chunk.model_dump_json(exclude_none=True)}\n\n"

    chunk = ChatCompletionChunk(
        id=completion_id,
        created=created,
        model=model_id,
        choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=CIRCUIT_BREAKER_INTERVENTION_TEXT))],
    )
    yield f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"

    end_chunk = ChatCompletionChunk(
        id=completion_id,
        created=created,
        model=model_id,
        choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(), finish_reason="stop")],
    )
    yield f"data: {end_chunk.model_dump_json(exclude_none=True)}\n\n"
    yield "data: [DONE]\n\n"


def build_circuit_breaker_stream(model_id: str) -> StreamingResponse:
    """Builds an SSE streaming response when circuit breaker trips."""
    return StreamingResponse(
        _stream_circuit_breaker_generator(model_id),
        media_type="text/event-stream",
        headers={"X-Symphonic-Circuit-Breaker": "tripped"},
    )


async def stream_openai_sse(
    llm_provider: ILLMProvider,
    messages: list[ChatMessage],
    config: LLMGenerationConfig,
    model_id: str,
    stream_guard: HybridAstStreamGuard | None = None,
    trace: PromptTraceSession | None = None,
) -> AsyncIterator[str]:
    """Streams LLM tokens via SSE, intercepting code blocks with AST validation and micro-repair."""
    completion_id = f"chatcmpl-{uuid.uuid4().hex[:24]}"
    created = int(time.time())
    first_chunk = ChatCompletionChunk(
        id=completion_id,
        created=created,
        model=model_id,
        choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(role="assistant"))],
    )
    yield f"data: {first_chunk.model_dump_json(exclude_none=True)}\n\n"

    raw_stream = llm_provider.stream_chat(messages, config=config)
    guarded_stream = stream_guard.intercept_stream(raw_stream) if stream_guard is not None else raw_stream
    collected: list[str] = []
    allowed_tools = extract_tool_names(config.tools)
    buffering_json = bool(allowed_tools)
    json_buf: list[str] = []
    had_tool_calls = False
    err_msg: str | None = None
    t0 = time.perf_counter()

    try:
        async for token_delta in guarded_stream:
            collected.append(token_delta)
            if buffering_json:
                json_buf.append(token_delta)
                joined = "".join(json_buf).lstrip()
                if joined and not joined.startswith(("{", "`", "<tool_call>")):
                    buffering_json = False
                    chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content="".join(json_buf)))])
                    json_buf.clear()
                    yield f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"
                continue
            chunk = ChatCompletionChunk(
                id=completion_id,
                created=created,
                model=model_id,
                choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=token_delta))],
            )
            yield f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"
            if tc := drain_tool_calls():
                had_tool_calls = True
                tc_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(tool_calls=tc))])
                yield f"data: {tc_chunk.model_dump_json(exclude_none=True)}\n\n"
        if buffering_json and json_buf:
            parsed, rem = parse_text_tool_calls("".join(json_buf), allowed_tools)
            if parsed:
                had_tool_calls = True
                tc_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(tool_calls=parsed))])
                yield f"data: {tc_chunk.model_dump_json(exclude_none=True)}\n\n"
            elif rem:
                chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=rem))])
                yield f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"
        if tc := drain_tool_calls():
            had_tool_calls = True
            tc_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(tool_calls=tc))])
            yield f"data: {tc_chunk.model_dump_json(exclude_none=True)}\n\n"
    except Exception as exc:
        err_msg = str(exc)
        err_chunk = ChatCompletionChunk(
            id=completion_id,
            created=created,
            model=model_id,
            choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=f"\n[Error: {exc}]"))],
        )
        yield f"data: {err_chunk.model_dump_json(exclude_none=True)}\n\n"
    finally:
        if trace is not None:
            trace.finalize(
                "".join(collected),
                llm_duration_ms=(time.perf_counter() - t0) * 1000.0,
                error=err_msg,
            )

    end_chunk = ChatCompletionChunk(
        id=completion_id,
        created=created,
        model=model_id,
        choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(), finish_reason="tool_calls" if had_tool_calls else "stop")],
    )
    yield f"data: {end_chunk.model_dump_json(exclude_none=True)}\n\n"
    yield "data: [DONE]\n\n"
