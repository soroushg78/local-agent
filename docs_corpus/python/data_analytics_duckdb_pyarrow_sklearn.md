# Python Data Ecosystem: DuckDB, PyArrow, SciPy & Scikit-learn

## DuckDB Analytical SQL Over Parquet, Polars & Pandas
DuckDB embeds a vectorized columnar SQL engine inside Python processes (`duckdb.connect()`), enabling zero-copy SQL joins and aggregations directly over Parquet files, Pandas DataFrames, and Polars LazyFrames.

```python
import duckdb


def query_parquet_metrics(parquet_glob: str) -> list[tuple[str, float]]:
    con = duckdb.connect(":memory:")
    rows = con.execute(
        """
        SELECT stack, AVG(latency_ms) AS mean_ms
        FROM read_parquet(?)
        WHERE status = 200
        GROUP BY stack
        ORDER BY mean_ms DESC
        """,
        [parquet_glob],
    ).fetchall()
    return [(str(stack), float(mean_ms)) for stack, mean_ms in rows]
```

## Apache Arrow (`pyarrow`) Columnar Tables & Parquet Partitioning
Use `pyarrow` and `pyarrow.parquet` for zero-copy IPC serialization, schema enforcement, and fast compressed Parquet reads/writes.

```python
import pyarrow as pa
import pyarrow.parquet as pq


def write_typed_parquet(records: list[dict[str, object]], output_path: str) -> None:
    schema = pa.schema([
        ("chunk_id", pa.string()),
        ("stack", pa.string()),
        ("score", pa.float32()),
    ])
    table = pa.Table.from_pylist(records, schema=schema)
    pq.write_table(table, output_path, compression="zstd")
```

## Scikit-learn Pipelines (`Pipeline`, `ColumnTransformer`)
Wrap preprocessing (`StandardScaler`, `OneHotEncoder`, `TfidfVectorizer`) and estimators inside `sklearn.pipeline.Pipeline` so transformations never leak validation/test statistics into training folds.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


def build_intent_classifier() -> Pipeline:
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=10000)),
        ("clf", LogisticRegression(max_iter=500)),
    ])
```
