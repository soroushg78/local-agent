# MySQL 8.0 / 8.4 Indexing, InnoDB Locking, JSON & Query Tuning

## Composite Indexes, Leftmost Prefix & Covering Indexes
InnoDB stores tables as clustered primary key B-Trees (`PRIMARY KEY`), and every secondary index appends the primary key at leaf nodes. Follow **Equality -> Sort -> Range** column ordering for composite indexes, and use covering indexes so `EXPLAIN` shows `Using index` without extra PK lookups.

```sql
CREATE INDEX idx_orders_user_status_created
ON orders (user_id, status, created_at, total_cents);

-- Uses equality on (user_id, status), range on created_at, and covers total_cents
EXPLAIN ANALYZE
SELECT created_at, total_cents
FROM orders
WHERE user_id = 42 AND status = 'paid' AND created_at >= '2026-01-01';
```

## InnoDB Transactions, Row Locks & `SKIP LOCKED` Queues
InnoDB defaults to `REPEATABLE READ`. Always acquire locks in deterministic primary-key order to avoid deadlocks, keep transactions short (never make external HTTP calls inside a transaction), and use `FOR UPDATE SKIP LOCKED` for concurrent job queues.

```sql
START TRANSACTION;

SELECT id, payload
FROM job_queue
WHERE status = 'queued' AND run_at <= NOW()
ORDER BY run_at ASC, id ASC
LIMIT 1
FOR UPDATE SKIP LOCKED;

UPDATE job_queue SET status = 'processing', locked_at = NOW() WHERE id = @job_id;
COMMIT;
```

## Native `JSON` Column Operations & Generated Columns
MySQL 8.0+ stores binary `JSON` documents and supports `->>` unquoted path extraction, `JSON_TABLE()`, and multi-valued indexes (`CAST(... AS UNSIGNED ARRAY)`). For fast lookups on JSON fields, define a `STORED` or `VIRTUAL` generated column and index it.

```sql
ALTER TABLE webhook_events
    ADD COLUMN event_type VARCHAR(64)
        GENERATED ALWAYS AS (JSON_UNQUOTE(JSON_EXTRACT(payload, '$.type'))) VIRTUAL,
    ADD INDEX idx_webhook_event_type (event_type);

SELECT id, payload->>'$.customer_id' AS customer_id
FROM webhook_events
WHERE event_type = 'invoice.paid';
```

## Foreign Keys, `utf8mb4` & Strict SQL Mode
Always use `ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci` so 4-byte Unicode (Persian/emoji) works safely without truncation, and keep `STRICT_TRANS_TABLES,NO_ZERO_DATE,ONLY_FULL_GROUP_BY` enabled in `sql_mode`.
