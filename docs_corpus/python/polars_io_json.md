# JSON files

Polars can read and write both standard JSON and newline-delimited JSON (NDJSON).

## Read

### JSON

Reading a JSON file should look familiar:

### Newline Delimited JSON

JSON objects that are delimited by newlines can be read into Polars in a much more performant way
than standard json.

Polars can read an NDJSON file into a `DataFrame` using the `read_ndjson` function:

## Write

## Scan

Polars allows you to _scan_ a NDJSON input. Scanning delays the actual parsing of the file and
instead returns a lazy computation holder called a `LazyFrame`.
