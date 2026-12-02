.. _agg-pipeline-limits:

# Aggregation Pipeline Limits

Aggregation operations with the `aggregate` command have the
following limitations.

## Result Size Restrictions

The `aggregate` command can either return a cursor or store
the results in a collection. Each document in the result set is subject
to the 16 mebibyte :limit:`BSON Document Size limit <BSON Document
Size>`. If any single document exceeds the :limit:`BSON Document Size
limit <BSON Document Size>`, the aggregation produces an error. The
limit only applies to the returned documents. During the pipeline
processing, the documents may exceed this size. The
`db.collection.aggregate()` method returns a cursor by default.

.. _stage-restrictions:

## Number of Stages Restrictions

MongoDB limits the number of :ref:`aggregation pipeline stages
<aggregation-pipeline-operator-reference>` allowed in a single 
pipeline to 1000. 
   
If an aggregation pipeline exceeds the stage limit before or after being parsed, 
you receive an error. 

.. _agg-memory-restrictions:

## Memory Restrictions

.. FYI -- 2.5.3 introduced the limit to $group and changed the limit for
   $sort from 10% to 100 MB.

Starting in MongoDB 6.0, the :parameter:`allowDiskUseByDefault` 
parameter controls whether pipeline stages that require more than 100 
megabytes of memory to execute write temporary files to disk by 
default.

- If :parameter:`allowDiskUseByDefault` is set to ``true``, pipeline
  stages that require more than 100 megabytes of memory to execute 
  write temporary files to disk by default. You can disable writing 
  temporary files to disk for specific ``find`` or ``aggregate`` 
  commands using the ``{ allowDiskUse: false }`` option.

- If :parameter:`allowDiskUseByDefault` is set to ``false``, pipeline
  stages that require more than 100 megabytes of memory to execute 
  raise an error by default. You can enable writing temporary files to 
  disk for specific ``find`` or ``aggregate`` using 
  the ``{ allowDiskUse: true }`` option.

The `$search` aggregation stage is not restricted to 
100 megabytes of RAM because it runs in a separate process.

Examples of stages that can write temporary files to disk when 
`allowDiskUse` is ``true`` are:

- `$bucket`
- `$bucketAuto`
- `$group`
- `$setWindowFields`
- `$sort` when the sort operation is not supported by an
  index
- `$sortByCount`

> **Note:** 

   Pipeline stages operate on streams of documents with each pipeline
   stage taking in documents, processing them, and then outputting the
   resulting documents.

   Some stages can't output any documents until they have processed all
   incoming documents. These pipeline stages must keep their stage
   output in RAM until all incoming documents are processed. As a
   result, these pipeline stages may require more space than the 100 MB
   limit.

If the results of one of your `$sort` pipeline stages exceed
the limit, consider `adding a $limit stage`.

In addition to the per-stage limit, a single operation can use no
more memory than the :ref:`per-operation memory limit
<operation-memory-limit>`.

.. _agg-memory-push-accumulator:

### ``$push`` Accumulator Memory Limit

The ``$push`` accumulator cannot write temporary files to disk. The
``internalQueryMaxPushBytes`` server parameter controls the ``$push`` memory
limit and if the accumulated array exceeds that limit, MongoDB returns an error
even when `allowDiskUse` is ``true``. By
default, the parameter is 104857600 bytes (100 megabytes). You can raise the
limit at runtime with the `setParameter` command, up to a maximum of
2147483647 bytes.

.. _operation-memory-limit:

## Per-Operation Memory Limit

Starting in MongoDB 9.0, MongoDB limits the total amount of memory
that a single query operation can use. The limit applies to the
combined memory of all memory-tracked stages of the operation.

Tracked memory includes:

- Blocking stages such as `$group` and `$sort`
- Expression evaluation
- Query execution stages that buffer records, such as geospatial
  proximity searches, counts that use an index, and updates

By default, the limit is 1 gigabyte or 20% of the memory available
to the server process, whichever is greater. MongoDB sets the
default when the server starts.

To change the per-operation limit, set the
:parameter:`internalQueryMaxMemoryUsageBytesPerOperation` parameter at startup,
at runtime, or with query settings.

For memory-intensive expressions that the per-operation limit does not cover,
MongoDB applies a limit on the maximum memory that a subset of expressions can
use. The default of this limit is 100 megabytes. To change this limit, set the
:parameter:`internalQueryMaxSingleExpressionMemoryUsageBytes` parameter at
startup or at runtime.

The per-operation limit is separate from the 100 megabyte per-stage
memory limit and doesn't change how stages spill to disk. To learn
about the per-stage limit, see `agg-memory-restrictions`.

If an operation exceeds the per-operation limit, MongoDB ends the
operation and returns one of the following errors:

- :error:`QueryExceededMemoryLimitNoDiskUseAllowed <292>` when a
  stage that can spill to disk exceeds the limit and
  ``allowDiskUse`` is ``false``. Run the operation with
  ``{ allowDiskUse: true }`` so that the stage spills to disk
  instead of failing.

- :error:`ExceededMemoryLimit <146>` for other operations that
  exceed the limit.

Most operations use much less memory than the limit. If an operation
returns a memory limit error, reduce the memory that the operation
requires by performing one or more of the following actions:

- Use an index to satisfy the sort so that MongoDB doesn't sort
  documents in memory. To learn more, see `sort-index-use`.

- Add a `$limit` stage after a `$sort` stage so
  that the sort keeps only the documents you need. To learn more,
  see `sort-limit-sequence`.

- Filter documents with `$match` as early as possible in the
  pipeline so that later stages process fewer documents. To learn more,
  see `agg-pipeline-optimization`.

To check per-operation memory usage, use these
`serverStatus` metrics:

- :serverstatus:`metrics.query.peakMemoryUsageOperation`
- :serverstatus:`metrics.query.operationsFailedDueToMemoryLimit`
- :serverstatus:`metrics.query.configuredMaxMemoryUsageBytesPerOperation`
