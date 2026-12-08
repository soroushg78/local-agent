"""OpenAI-compatible API router (/v1/chat/completions and /v1/models) for Roo Code."""

from __future__ import annotations

import hashlib
import json
import time
import urllib.parse
import uuid

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse, StreamingResponse

from src.adapters.telemetry.prompt_trace_logger import drain_tool_calls, snapshot_context
from src.application.context.pipeline_context import PipelineContext
from src.application.stream.tool_call_parser import extract_tool_names, parse_text_tool_calls
from src.config.container import AppContainer
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import CircuitOpenError, TranspilationError
from src.ports.outbound.llm_provider_port import LLMGenerationConfig
from src.presentation.api.sse_stream_builder import (
    build_circuit_breaker_json,
    build_circuit_breaker_stream,
    stream_openai_sse,
)
from src.presentation.schemas.openai_DTOs import (
    ChatCompletionChoice,
    ChatCompletionChoiceMessage,
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatCompletionUsage,
    ModelCard,
    ModelListResponse,
)

router = APIRouter(prefix="/v1", tags=["OpenAI Compatible API"])

_PERSIAN_REPLY_DIRECTIVE = "\n\n(Reply to the user in Persian.)"


def _get_container(request: Request) -> AppContainer:
    return request.app.state.container  # type: ignore[no-any-return]


def _to_ascii_header(value: str, limit: int = 200) -> str:
    return urllib.parse.quote(value[:limit], safe=" /-_.")


async def _prepare_messages(req: ChatCompletionRequest, container: AppContainer) -> tuple[list[ChatMessage], bool, str, str]:
    domain_msgs = [
        ChatMessage(
            role=MessageRole(m.role),
            content=m.text_content(),
            name=m.name,
            openai_tool_calls=tuple(m.tool_calls or ()),
            tool_call_id=m.tool_call_id,
        )
        for m in req.messages
    ]
    last_user_idx = next(
        (
            i
            for i in range(len(domain_msgs) - 1, -1, -1)
            if (domain_msgs[i].role == MessageRole.USER and not domain_msgs[i].content.lstrip().startswith("<environment_details>"))
            or "<user_message>" in domain_msgs[i].content.lower()
        ),
        None,
    )
    if last_user_idx is None:
        last_user_idx = next((i for i in range(len(domain_msgs) - 1, -1, -1) if domain_msgs[i].role == MessageRole.USER), None)
    if last_user_idx is None:
        return domain_msgs, False, "", ""
    user_msg = domain_msgs[last_user_idx]
    raw_prompt = user_msg.content
    if container.pipeline_stages or not user_msg.contains_persian():
        return domain_msgs, False, "", raw_prompt
    try:
        result = await container.prompt_transpiler.transpile(raw_prompt)
    except TranspilationError:
        return domain_msgs, False, "", raw_prompt
    if result.was_translated:
        domain_msgs[last_user_idx] = user_msg.with_content(f"{result.english_spec}{_PERSIAN_REPLY_DIRECTIVE}")
    return domain_msgs, result.was_translated, result.english_spec, raw_prompt


def _build_gen_config(req: ChatCompletionRequest, container: AppContainer) -> LLMGenerationConfig:
    stops = (req.stop,) if isinstance(req.stop, str) else tuple(req.stop or ())
    max_tokens = req.max_tokens or container.token_budget.output_reserve
    return LLMGenerationConfig(temperature=req.temperature, max_tokens=max_tokens, stop_sequences=stops, tools=tuple(req.tools or ()), tool_choice=req.tool_choice)


@router.get("/models", response_model=ModelListResponse)
async def list_models(request: Request) -> ModelListResponse:
    """Returns the served local model metadata in OpenAI /v1/models format."""
    container = _get_container(request)
    return ModelListResponse(data=[ModelCard(id=container.settings.served_model_name)])


@router.post("/chat/completions", response_model=None)
async def chat_completions(payload: ChatCompletionRequest, request: Request) -> StreamingResponse | JSONResponse:
    """OpenAI-compatible chat completion endpoint with 9-stage pipeline, AST guard, & SSE."""
    container = _get_container(request)
    domain_msgs, was_transpiled, english_spec, raw_prompt = await _prepare_messages(payload, container)
    gen_config = _build_gen_config(payload, container)
    model_id = payload.model or container.settings.served_model_name
    first_non_sys = next((m.content for m in domain_msgs if m.role != MessageRole.SYSTEM and m.content.strip()), "")
    stable_sid = hashlib.sha256(first_non_sys.encode("utf-8")).hexdigest()[:12] if first_non_sys else uuid.uuid4().hex[:8]
    session_id = request.headers.get("x-session-id") or request.headers.get("x-request-id") or stable_sid
    trace = container.prompt_trace_logger.start_trace(
        session_id=session_id,
        model_id=model_id,
        stream=bool(payload.stream),
        raw_prompt=raw_prompt,
        incoming_messages=domain_msgs,
        gen_config=gen_config,
    )
    trace.record_transpilation(was_transpiled, english_spec)

    if container.pipeline_stages:
        ctx = PipelineContext.create_initial(
            session_id=session_id,
            raw_prompt=raw_prompt,
            messages=domain_msgs,
            token_budget=container.token_budget,
            temperature=payload.temperature if payload.temperature is not None else 0.2,
        )
        if payload.tools:
            ctx.tools_tokens = await container.tokenizer.count_tokens(json.dumps(payload.tools))
        try:
            for stage in container.pipeline_stages:
                before = snapshot_context(ctx)
                t_stage = time.perf_counter()
                ctx = await stage.execute(ctx)
                trace.record_stage(stage.stage_name, (time.perf_counter() - t_stage) * 1000.0, before, snapshot_context(ctx), ctx)
            domain_msgs = ctx.messages
            was_transpiled = ctx.was_transpiled
            english_spec = ctx.transpiled_prompt if was_transpiled else english_spec
            gen_config = LLMGenerationConfig(
                temperature=ctx.temperature,
                max_tokens=gen_config.max_tokens,
                stop_sequences=gen_config.stop_sequences,
                tools=gen_config.tools,
                tool_choice=gen_config.tool_choice,
            )
        except CircuitOpenError as exc:
            trace.record_circuit_breaker(str(exc))
            trace.finalize("", error=f"CircuitOpenError: {exc}")
            if payload.stream:
                return build_circuit_breaker_stream(model_id)
            return build_circuit_breaker_json(model_id)

    try:
        prompt_tokens = await container.tokenizer.count_messages_tokens(domain_msgs)
        trace.record_token_count(prompt_tokens)
    except Exception as exc:
        trace.finalize("", error=f"Tokenizer unavailable: {exc}")
        raise HTTPException(status_code=503, detail=f"Tokenizer unavailable: {exc}") from exc

    headers = {
        "X-Symphonic-Transpiled": "true" if was_transpiled else "false",
        "X-Symphonic-Prompt-Tokens": str(prompt_tokens),
        "X-Symphonic-Session-Id": session_id,
        "X-Symphonic-Trace-File": trace.file_path.name,
    }
    if was_transpiled and english_spec:
        headers["X-Symphonic-Transpiled-Spec"] = _to_ascii_header(english_spec)

    await container.emit_telemetry(
        event_type="PROMPT_PROCESSED",
        stage_name="Stage 2: BilingualPromptTranspiler",
        session_id=session_id,
        payload={"raw_persian": raw_prompt, "transpiled_spec": english_spec, "was_transpiled": was_transpiled, "token_budget": {"prompt": prompt_tokens, "reserve": gen_config.max_tokens}},
    )

    if payload.stream:
        return StreamingResponse(
            stream_openai_sse(llm_provider=container.llm_provider, messages=domain_msgs, config=gen_config, model_id=model_id, stream_guard=container.stream_guard, trace=trace),
            media_type="text/event-stream",
            headers=headers,
        )

    t_llm = time.perf_counter()
    try:
        reply_text = await container.llm_provider.complete(domain_msgs, config=gen_config)
        completion_tokens = await container.tokenizer.count_tokens(reply_text)
        trace.finalize(reply_text, completion_tokens=completion_tokens, llm_duration_ms=(time.perf_counter() - t_llm) * 1000.0)
    except Exception as exc:
        trace.finalize("", llm_duration_ms=(time.perf_counter() - t_llm) * 1000.0, error=f"LLM inference engine error: {exc}")
        raise HTTPException(status_code=503, detail=f"LLM inference engine error: {exc}") from exc

    tc = drain_tool_calls()
    if not tc and gen_config.tools:
        tc, reply_text = parse_text_tool_calls(reply_text, extract_tool_names(gen_config.tools))
    choice = ChatCompletionChoice(message=ChatCompletionChoiceMessage(content=reply_text, tool_calls=tc or None), finish_reason="tool_calls" if tc else "stop")
    response_body = ChatCompletionResponse(
        model=model_id,
        choices=[choice],
        usage=ChatCompletionUsage(prompt_tokens=prompt_tokens, completion_tokens=completion_tokens, total_tokens=prompt_tokens + completion_tokens),
    )
    return JSONResponse(content=response_body.model_dump(), headers=headers)
