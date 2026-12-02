# Python Vector, Graph, State, SQL & HTTP Data Clients

## Qdrant (`AsyncQdrantClient`) — `query_points`, Filters & Upsert
Modern `qdrant-client` (v1.10+) replaces `.search()` with `.query_points(collection_name=..., query=..., query_filter=..., limit=...)`, returning `QueryResponse.points`. Always use deterministic integer or UUID point IDs for idempotent upserts.

```python
from qdrant_client import AsyncQdrantClient, models


async def search_docs(
    client: AsyncQdrantClient,
    collection: str,
    query_vec: list[float],
    stacks: list[str],
    limit: int = 10,
) -> list[models.ScoredPoint]:
    flt = (
        models.Filter(
            should=[
                models.FieldCondition(key="stack", match=models.MatchValue(value=s))
                for s in stacks
            ]
        )
        if stacks
        else None
    )
    response = await client.query_points(
        collection_name=collection,
        query=query_vec,
        query_filter=flt,
        limit=limit,
        with_payload=True,
    )
    return response.points
```

## Redis (`redis.asyncio`) Atomic Counters, TTL & JSON State
Use `INCR` + `EXPIRE` inside a pipeline or Lua script for atomic anti-loop counters, and JSON-serialized keys with TTL for session state.

```python
import json
import redis.asyncio as aioredis


async def increment_with_ttl(
    client: aioredis.Redis,
    key: str,
    ttl_seconds: int = 3600,
) -> int:
    async with client.pipeline(transaction=True) as pipe:
        pipe.incr(key)
        pipe.expire(key, ttl_seconds)
        count, _ = await pipe.execute()
    return int(count)


async def save_json_state(client: aioredis.Redis, key: str, data: dict[str, object]) -> None:
    await client.set(key, json.dumps(data), ex=3600)
```

## FalkorDB OpenCypher Graph Queries
Store code contracts and file `DEPENDS_ON` relationships in FalkorDB via parameterized Cypher queries (`$params`) to avoid query injection and enable fast 1-hop dependency traversal.

```python
from falkordb import FalkorDB


def get_one_hop_contracts(host: str, port: int, file_path: str) -> list[dict[str, object]]:
    db = FalkorDB(host=host, port=port)
    graph = db.select_graph("symphonic_code_graph")
    result = graph.ro_query(
        "MATCH (f:File {path: $path})-[:DEPENDS_ON]->(dep:File) RETURN dep.path, dep.contract",
        params={"path": file_path},
    )
    return [{"path": row[0], "contract": row[1]} for row in result.result_set]
```

## HTTPX Async Streaming & SQLAlchemy 2.0 Async Sessions
Use `client.stream("POST", ...)` with `aiter_lines()` for SSE consumption, and `select()` + `async_sessionmaker` for non-blocking SQL queries in SQLAlchemy 2.0.

```python
import httpx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def stream_sse_lines(client: httpx.AsyncClient, url: str, payload: dict[str, object]) -> list[str]:
    lines: list[str] = []
    async with client.stream("POST", url, json=payload) as resp:
        resp.raise_for_status()
        async for line in resp.aiter_lines():
            if line.startswith("data: "):
                lines.append(line[6:])
    return lines


async def fetch_by_id[T](session: AsyncSession, model: type[T], row_id: int) -> T | None:
    stmt = select(model).where(getattr(model, "id") == row_id)
    res = await session.execute(stmt)
    return res.scalar_one_or_none()
```
