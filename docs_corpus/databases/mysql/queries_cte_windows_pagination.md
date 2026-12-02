# MySQL 8.0 / 8.4 Queries, Joins, CTEs & Window Functions

## SELECT Query Order, Joins & Index-Friendly Predicates
Write sargable `WHERE` clauses so MySQL's InnoDB B-Tree indexes remain usable—never wrap indexed columns in functions like `YEAR(created_at) = 2026`; instead use half-open range predicates `created_at >= '2026-01-01' AND created_at < '2027-01-01'`.

```sql
SELECT
    o.id AS order_id,
    u.email,
    o.total_cents,
    o.created_at
FROM orders AS o
INNER JOIN users AS u ON u.id = o.user_id
WHERE o.status = 'paid'
  AND o.created_at >= '2026-01-01 00:00:00'
  AND o.created_at <  '2026-02-01 00:00:00'
ORDER BY o.created_at DESC, o.id DESC
LIMIT 50;
```

## Common Table Expressions (`WITH` & `WITH RECURSIVE`)
MySQL 8.0+ supports standard CTEs and recursive CTEs for hierarchical trees (categories, org charts, DAG dependency traversal). Set `cte_max_recursion_depth` to guard against cyclic graphs.

```sql
WITH RECURSIVE category_tree AS (
    SELECT id, parent_id, name, 0 AS depth, CAST(id AS CHAR(255)) AS path
    FROM categories
    WHERE parent_id IS NULL
    UNION ALL
    SELECT c.id, c.parent_id, c.name, ct.depth + 1, CONCAT(ct.path, '/', c.id)
    FROM categories AS c
    INNER JOIN category_tree AS ct ON c.parent_id = ct.id
    WHERE ct.depth < 10
)
SELECT id, name, depth, path
FROM category_tree
ORDER BY path;
```

## Window Functions (`ROW_NUMBER`, `DENSE_RANK`, `LAG`, `SUM() OVER`)
Window functions compute analytics across partitions without collapsing rows like `GROUP BY`. Always index the `(PARTITION BY col, ORDER BY col)` prefix when running pagination or top-N-per-group queries.

```sql
WITH ranked_orders AS (
    SELECT
        user_id,
        id AS order_id,
        total_cents,
        created_at,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY created_at DESC, id DESC) AS rn,
        SUM(total_cents) OVER (PARTITION BY user_id) AS lifetime_spend_cents
    FROM orders
    WHERE status = 'paid'
)
SELECT user_id, order_id, total_cents, lifetime_spend_cents
FROM ranked_orders
WHERE rn <= 3;
```

## Keyset (Cursor) Pagination vs OFFSET Pagination
Avoid `LIMIT 20 OFFSET 100000` on large InnoDB tables—MySQL must scan and discard 100,020 rows. Use tuple comparison `(created_at, id) < (?, ?)` backed by a composite index `INDEX idx_orders_created_id (created_at DESC, id DESC)`.

```sql
SELECT id, user_id, total_cents, created_at
FROM orders
WHERE (created_at, id) < ('2026-11-01 12:00:00', 98421)
ORDER BY created_at DESC, id DESC
LIMIT 25;
```

## Safe Upserts (`INSERT ... ON DUPLICATE KEY UPDATE` with Alias)
MySQL 8.0.19+ deprecates `VALUES(col)` inside `ON DUPLICATE KEY UPDATE`; prefer row/column aliases (`AS new`) for clean atomic upserts.

```sql
INSERT INTO daily_metrics (metric_date, metric_key, hit_count)
VALUES ('2026-12-02', 'api.completions', 1) AS new
ON DUPLICATE KEY UPDATE
    hit_count = daily_metrics.hit_count + new.hit_count;
```
