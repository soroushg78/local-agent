# CSV

## Read & write

Reading a CSV file should look familiar:

Writing a CSV file is similar with the `write_csv` function:

## Scan

Polars allows you to _scan_ a CSV input. Scanning delays the actual parsing of the file and instead
returns a lazy computation holder called a `LazyFrame`.

If you want to know why this is desirable, you can read more about these Polars optimizations
[here](../concepts/lazy-api.md).
