"""OpenAI-compatible API router (/v1/chat/completions and /v1/models) for Roo Code."""

from __future__ import annotations

from collections.abc import AsyncIterator
import time
import urllib.parse
import uuid

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse, StreamingResponse

from src.config.container import AppContainer
from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.exceptions.domain_exceptions import TranspilationError
from src.ports.outbound.llm_provider_port import LLMGenerationConfig
from src.presentation.schemas.openai_DTOs import (
    ChatCompletionChoice,
    ChatCompletionChoiceMessage,
    ChatCompletionChunk,
    ChatCompletionChunkChoice,
    ChatCompletionChunkDelta,
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatCompletionUsage,
    ModelCard,
    ModelListResponse,
)

router = APIRouter(prefix="/v1", tags=["OpenAI Compatible API"])

_PERSIAN_REPLY_DIRECTIVE = (
    "\n\n[Language Instruction: Reason on this English specification, keep all code "
    "and identifiers in English, and write your explanatory text in Persian.]"
)


def _get_container(request: Request) -> AppContainer:
    return request.app.state.container  # type: ignore[no-any-return]


def _to_ascii_header(value: str, limit: int = 200) -> str:
    return urllib.parse.quote(value[:limit], safe=" /-_.")


async def _prepare_messages(
    req: ChatCompletionRequest,
    container: AppContainer,
) -> tuple[list[ChatMessage], bool, str, str]:
    domain_msgs = [ChatMessage(role=MessageRole(m.role), content=m.text_content(), name=m.name) for m in req.messages]
    last_user_idx = next((i for i in range(len(domain_msgs) - 1, -1, -1) if domain_msgs[i].role == MessageRole.USER), None)
    if last_user_idx is None:
        return domain_msgs, False, "", ""

    user_msg = domain_msgs[last_user_idx]
    raw_prompt = user_msg.content
    if not user_msg.contains_persian():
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
    return LLMGenerationConfig(temperature=req.temperature, max_tokens=max_tokens, stop_sequences=stops)


@router.get("/models", response_model=ModelListResponse)
async def list_models(request: Request) -> ModelListResponse:
    """Returns the served local model metadata in OpenAI /v1/models format."""
    container = _get_container(request)
    return ModelListResponse(data=[ModelCard(id=container.settings.served_model_name)])


@router.post("/chat/completions", response_model=None)
async def chat_completions(payload: ChatCompletionRequest, request: Request) -> StreamingResponse | JSONResponse:
    """OpenAI-compatible chat completion endpoint with Persian transpilation & SSE."""
    container = _get_container(request)
    domain_msgs, was_transpiled, english_spec, raw_prompt = await _prepare_messages(payload, container)
    gen_config = _build_gen_config(payload, container)
    model_id = payload.model or container.settings.served_model_name
    session_id = request.headers.get("x-session-id") or request.headers.get("x-request-id") or uuid.uuid4().hex[:8]

    try:
        prompt_tokens = await container.tokenizer.count_messages_tokens(domain_msgs)
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Tokenizer unavailable: {exc}") from exc

    headers = {
        "X-Symphonic-Transpiled": "true" if was_transpiled else "false",
        "X-Symphonic-Prompt-Tokens": str(prompt_tokens),
        "X-Symphonic-Session-Id": session_id,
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
        return StreamingResponse(_stream_sse_response(container, domain_msgs, gen_config, model_id), media_type="text/event-stream", headers=headers)

    try:
        reply_text = await container.llm_provider.complete(domain_msgs, config=gen_config)
        completion_tokens = await container.tokenizer.count_tokens(reply_text)
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"LLM inference engine error: {exc}") from exc

    response_body = ChatCompletionResponse(
        model=model_id,
        choices=[ChatCompletionChoice(message=ChatCompletionChoiceMessage(content=reply_text))],
        usage=ChatCompletionUsage(prompt_tokens=prompt_tokens, completion_tokens=completion_tokens, total_tokens=prompt_tokens + completion_tokens),
    )
    return JSONResponse(content=response_body.model_dump(), headers=headers)


async def _stream_sse_response(container: AppContainer, messages: list[ChatMessage], config: LLMGenerationConfig, model_id: str) -> AsyncIterator[str]:
    completion_id = f"chatcmpl-{uuid.uuid4().hex[:24]}"
    created = int(time.time())
    first_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(role="assistant"))])
    yield f"data: {first_chunk.model_dump_json(exclude_none=True)}\n\n"

    try:
        async for token_delta in container.llm_provider.stream_chat(messages, config=config):
            chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=token_delta))])
            yield f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"
    except Exception as exc:
        err_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(content=f"\n[Error: {exc}]"))])
        yield f"data: {err_chunk.model_dump_json(exclude_none=True)}\n\n"

    end_chunk = ChatCompletionChunk(id=completion_id, created=created, model=model_id, choices=[ChatCompletionChunkChoice(delta=ChatCompletionChunkDelta(), finish_reason="stop")])
    yield f"data: {end_chunk.model_dump_json(exclude_none=True)}\n\n"
    yield "data: [DONE]\n\n"
