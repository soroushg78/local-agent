# Python 3.12+ Modern Syntax, Typing, Protocols & AsyncIO

## Dataclasses, Slots & Structural Subtyping (`Protocol`)
Use `@dataclass(frozen=True, slots=True)` for domain value objects and `typing.Protocol` for hexagonal ports without coupling adapters via inheritance.

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass(frozen=True, slots=True)
class TokenUsage:
    prompt_tokens: int
    completion_tokens: int

    @property
    def total(self) -> int:
        return self.prompt_tokens + self.completion_tokens


@runtime_checkable
class TokenizerPort(Protocol):
    async def count_tokens(self, text: str) -> int: ...
```

## PEP 695 Type Parameters (`class Box[T]`, `def first[T]`)
Python 3.12+ simplifies generic functions and classes cleanly without manual `TypeVar` declarations.

```python
from collections.abc import Iterable


def first_matching[T](items: Iterable[T], predicate: callable[[T], bool]) -> T | None:
    for item in items:
        if predicate(item):
            return item
    return None
```

## Structured Concurrency with `asyncio.TaskGroup` & `Semaphore`
Prefer `asyncio.TaskGroup()` over bare `asyncio.gather()` for automatic task cancellation on failure, and guard concurrency with `asyncio.Semaphore` when hitting rate-limited services.

```python
import asyncio
from collections.abc import Coroutine
from typing import Any


async def run_bounded[T](
    tasks: list[Coroutine[Any, Any, T]],
    max_concurrency: int = 8,
) -> list[T]:
    sem = asyncio.Semaphore(max_concurrency)
    results: list[T] = []

    async def _worker(coro: Coroutine[Any, Any, T]) -> T:
        async with sem:
            return await coro

    async with asyncio.TaskGroup() as tg:
        handles = [tg.create_task(_worker(c)) for c in tasks]

    for handle in handles:
        results.append(handle.result())
    return results
```

## Async Context Managers & Resource Cleanup
Use `@asynccontextmanager` from `contextlib` to guarantee deterministic closing of HTTP clients, DB pools, and telemetry sinks.

```python
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
import httpx


@asynccontextmanager
async def managed_client(base_url: str) -> AsyncIterator[httpx.AsyncClient]:
    client = httpx.AsyncClient(base_url=base_url, timeout=15.0)
    try:
        yield client
    finally:
        await client.aclose()
```
