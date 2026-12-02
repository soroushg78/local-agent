# FastAPI Production Patterns, Lifespan, Streaming & WebSockets

## Application Factory, Lifespan & Dependency Injection (`Depends`)
Manage singletons (DB pools, Qdrant/Redis clients, telemetry sinks) in FastAPI's `@asynccontextmanager` `lifespan` instead of deprecated `@app.on_event`. Attach them to `app.state` and expose typed dependencies via `Depends`.

```python
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Request
from pydantic import BaseModel, Field


class AppState:
    def __init__(self, model_name: str) -> None:
        self.model_name = model_name

    async def aclose(self) -> None:
        return None


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.container = AppState(model_name="qwen2.5-coder-7b")
    try:
        yield
    finally:
        await app.state.container.aclose()


def get_container(request: Request) -> AppState:
    return request.app.state.container  # type: ignore[no-any-return]


router = APIRouter(prefix="/v1", tags=["Inference"])


class CompletionPayload(BaseModel):
    prompt: str = Field(..., min_length=1)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)


@router.post("/complete")
async def complete(
    body: CompletionPayload,
    container: Annotated[AppState, Depends(get_container)],
) -> dict[str, str]:
    return {"model": container.model_name, "echo": body.prompt}
```

## Server-Sent Events (SSE) with `StreamingResponse`
Yield `data: <json>\n\n` frames followed by `data: [DONE]\n\n` with `media_type="text/event-stream"` for OpenAI-compatible token streaming.

```python
from collections.abc import AsyncIterator
import json
from fastapi.responses import StreamingResponse


async def token_generator() -> AsyncIterator[str]:
    for token in ["def ", "add(a, b):", " return a + b"]:
        payload = json.dumps({"choices": [{"delta": {"content": token}}]})
        yield f"data: {payload}\n\n"
    yield "data: [DONE]\n\n"


def stream_endpoint() -> StreamingResponse:
    return StreamingResponse(token_generator(), media_type="text/event-stream")
```

## Live WebSockets (`WebSocketDisconnect`) & Error Mapping
Keep a set of active `WebSocket` connections, clean disconnected clients in `except WebSocketDisconnect`, and map domain exceptions cleanly to HTTP `4xx`/`5xx` via `HTTPException` or `@app.exception_handler`.

```python
from fastapi import WebSocket, WebSocketDisconnect


async def hud_websocket(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        await websocket.send_json({"status": "connected"})
        while True:
            msg = await websocket.receive_text()
            if msg == "ping":
                await websocket.send_text("pong")
    except WebSocketDisconnect:
        pass
```
