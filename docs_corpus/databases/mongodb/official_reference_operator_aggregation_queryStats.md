===============================

# $queryStats (aggregation stage)

## Definition

.. pipeline:: $queryStats

> **Note:** 

   The ``$queryStats`` aggregation stage is unsupported and is not
   guaranteed to be stable in a future release. Don't build
   functionality that relies on a specific output format of this stage,
   since the output may change in a future release.

Returns runtime statistics for recorded queries.

``$queryStats`` collects and reports metrics for
`~db.collection.aggregate()`, `~db.collection.find()`,
`~db.collection.distinct()`, `~db.collection.count()`,
`~db.collection.update()`, `~db.collection.insert()`,
`~db.collection.deleteOne()`, and
`~db.collection.deleteMany()` queries. ``$queryStats`` does
not collect information for queries that use :ref:`{+qe+}
<qe-manual-feature-qe>`.

## Requirements

The ``$queryStats`` stage is enabled on deployments hosted on
:atlas:`MongoDB Atlas </>` with a cluster tier of at least M10.

To run the ``$queryStats`` stage, your pipeline must meet the following
requirements:

- The pipeline must be run on the ``admin`` database.

- ``$queryStats`` must be the first stage in the pipeline.

## Syntax

```javascript
db.adminCommand( {
   aggregate: 1,
   pipeline: [
      {
         $queryStats: {
            transformIdentifiers: {
               algorithm: <string>,
               hmacKey: <binData> /* subtype 8 - used for sensitive data */
            }
         }
      }
   ],
   cursor: { }
 } )
```

> **Note:** 

   You cannot run ``$queryStats`` on a specific collection. For complete
   examples, see `queryStats-examples`.

### Command Fields

``$queryStats`` takes the following fields:

## Access Control

If your deployment enforces access control, the user running
``$queryStats`` must have the following permissions:

- To run ``$queryStats`` without the ``transformIdentifiers`` option,
  the user must have the :authaction:`queryStatsRead` privilege action.

- To run ``$queryStats`` with the ``transformIdentifiers`` option, the
  user must have the both the :authaction:`queryStatsRead` and
  :authaction:`queryStatsReadTransformed` privilege actions.
 
The built-in :authrole:`clusterMonitor` role provides the
``queryStatsRead`` and ``queryStatsReadTransformed`` privileges. The
following example grants the ``clusterMonitor`` role on the ``admin``
database:

```javascript
db.grantRolesToUser(
   "<user>",
   [ { role: "clusterMonitor", db: "admin" } ]
)
```

## Behavior

The following sections describe behavioral details of the
``$queryStats`` stage.

### How $queryStats Tracks Query Statistics

Statistics for the ``$queryStats`` stage are tracked in a virtual
collection that is stored in-memory. The memory limit for the virtual
collection is 1% of the system's total memory.

### How $queryStats Samples Operations

.. versionadded:: 9.0

Starting in MongoDB 9.0, ``$queryStats`` collects stats for a sample of 1% of
read and write operations by default. To change the sampling rate, set the
:parameter:`internalQueryStatsSampleRate` parameter for read operations
or the :parameter:`internalQueryStatsWriteCmdSampleRate` parameter for
write operations. Both parameters accept a value between ``0.0`` and
``1.0``.

Because ``$queryStats`` reports only the operations that MongoDB
samples, its output represents a subset of the operations run against
your deployment. Counts and execution times reflect only the sampled
operations.

### How $queryStats Groups Returned Documents

``$queryStats`` groups queries with common properties into the same
output document. The resulting document is called a **query stats
entry**.

``$queryStats`` groups similar queries together by normalizing
user-provided field values to their data types. For example, a filter
specified as ``{ item: 'card' }`` is normalized to ``{ item :
'?string'}``. ``$queryStats`` also normalizes the values of some query
options like ``hint`` and ``comment``.

``$queryStats`` preserves literal values for options like
``readConcern`` and ``readPreference``.

For the complete list of options included in a query stats entry, see
`queryStats-find-query-shape`.

### How $queryStats Transforms Data Using transformIdentifiers

When an HMAC key is specified to the ``transformIdentifiers`` option,
``$queryStats`` uses the HMAC key to apply an HMAC-SHA-256 hash function
on the following data:

- Document field names

- Collection names

- Database names

``$queryStats`` **does not** apply the HMAC transformation to the
following data:

- MQL keywords such as operator names (for example, ``$gte``).

- Parameter names such as the ``partitionBy`` parameter in
  `$setWindowFields`.

- Field values. ``$queryStats`` normalizes field values in a query to
  their data types (such as number or string) when the query is
  recorded. ``$queryStats`` never stores field values that contain user
  data.

For an example of transformed output, see
`queryStats-example-transformed`.

### $queryStats Log Entries

.. |queryStats| replace:: ``$queryStats``

MongoDB records |queryStats| operations in the :atlas:`deployment logs
</mongodb-logs/>`. By default, MongoDB only logs the invocation of
``$queryStats`` operations, not the operation's output. For
``$queryStats`` operations that include the ``transformIdentifiers``
option, you can specify whether the transformed output is included in
the log entry.

To learn how to control ``$queryStats`` logging behavior, see
`queryStats-toggle-logging`.

.. _queryStats-change-stream-behavior:

### Change Streams

Query stats for `change streams` are updated when
one of these events occur:

- A cursor is created
- A `getMore` operation completes
- A cursor closes

Query stats reported for change streams have these behaviors:

- Execution metrics such as ``totalExecMicros`` contain information for
  the most recent operation (cursor creation, ``getMore``, or cursor close).

- Internal ``getMore`` operations increment the ``execCount`` metric.

- ``firstResponseExecMicros`` and ``totalExecMicros`` are always the
  same because stats are collected and updated for each ``getMore``
  operation.

- When the cursor closes, ``lastExecutionMicros`` is 0.

### Sharded Cluster Behavior

.. versionadded:: 8.3

In sharded clusters, MongoDB records query statistics separately on
each ``mongod`` and ``mongos`` when ``$queryStats`` is enabled. Shard
servers also record statistics for queries that originate from
``mongos``. These provide more complete shard-level metrics for queries
that users route through ``mongos``.

.. _queryStats-output:

## Output

``$queryStats`` returns an array of query stats entries. Some query
stats entry properties contain literal values, and some properties are
normalized to group common queries.

> **Note:** 

   MongoDB 9.0 updates the ``$queryStats`` output structure to improve metrics
   organization. 

Query stats entries contain the following top-level documents:

Each document in the output array contains the following fields:

.. _queryStats-planShapeCounters:

### Plan Shape Counters

.. versionadded:: 9.0

The ``metrics.queryPlanner.planShapeCounters`` document records how
often MongoDB selected each plan shape for queries with the given key.
Use these counters to learn which query plans your workload relies on
most.

``planShapeCounters`` contains up to four subdocuments, which each map
counter names to counts:

Each counter increments by at most one for each query execution, even if
the plan uses the corresponding stage or access path many times. For
example, a plan with 1,000 branches under an ``$or`` stage increments
the matching ``$or`` node counter by one, not by 1,000. As a result, the
counters record how many executions used a stage, not how many times
each execution used it.

MongoDB omits counters with a count of zero and omits subdocuments that
contain no counters. If none of the recorded queries produced plan shape
counters, MongoDB omits the ``planShapeCounters`` document entirely. For
example, a query that matches a single document by ``_id`` uses a fast
path that doesn't match any tracked plan shape, so its query stats entry
contains no ``planShapeCounters`` document.

MongoDB records plan shape counters only for the top-level query. For
example, MongoDB does not record counters for the foreign side of a
`$lookup` stage.

### Pattern Counters

Each pattern counter name lists the stages of the winning plan in
order, starting with the access path stage. For example,
``ixscanFetchSort`` counts winning plans that use an index scan, fetch
the matching documents, and then sort them.

Pattern names describe plans at a coarse level. They omit limit and skip
stages, and they don't distinguish whether a stage applies a filter or
which type of projection a plan uses. To determine those details, combine
a pattern counter with the ``nodes`` counters and the
`query shape` for the entry.

``patterns`` can contain the following counters:

### Node Counters

MongoDB records node counters after it selects the query execution
engine, so the counters include the plan stages that represent
aggregation stages pushed down to the :ref:`slot-based engine
<sbe-landing>`.

``nodes`` can contain the following counters:

### Access Path Counters

``accessPaths`` can contain the following counters:

### Engine Counters

``engines`` can contain the following counters:

.. _queryStats-collectionType:

### Collection Type

The ``key.collectionType`` field indicates the type of collection that
the recorded query was issued on. The ``collectionType`` can be one of
the following values:

.. _queryStats-queryShape:

### Query Shape

The ``key.queryShape`` document contains query shape fields. To learn
about query shapes, see `query-shapes`.

The fields in ``key.queryShape`` vary based on the
command that resulted in the query stats entry. ``$queryStats`` creates
query stats entries for `aggregate`, `find`,
`distinct`, `count`, `update`,
`insert`, and `delete` commands.

Each query shape property corresponds to a query option. For example,
``key.queryShape.sort`` corresponds to the `~cursor.sort()`
specification for the query shape.

.. _queryStats-find-query-shape:

### find Command Query Shape

The following table describes the query shape properties for ``find``
commands.

.. _queryStats-aggregate-query-shape:

### aggregate Command Query Shape

The following table describes the query shape properties for
``aggregate`` commands.

.. _queryStats-distinct-query-shape:

### distinct Command Query Shape

The following table describes the query shape properties for
``distinct`` commands.

.. _queryStats-count-query-shape:

### count Command Query Shape

The following table describes the query shape properties for
``count`` commands.

.. _queryStats-update-query-shape:

### update Command Query Shape

.. versionadded:: 9.0

The following table describes the query shape properties for
``update`` commands. ``$queryStats`` tracks query shape statistics
for each update statement in the ``updates`` array, not for the
top-level ``update`` command as a whole.

> **Note:** 

   ``$queryStats`` does not collect query shape statistics for
   ``update`` operations on :ref:`time series collections
   <manual-timeseries-collection>`.

.. _queryStats-insert-query-shape:

### insert Command Query Shape

.. versionadded:: 9.0

The following table describes the query shape properties for
``insert`` commands. ``$queryStats`` tracks query shape statistics
once for the entire ``insert`` command, not for each document in the
``documents`` array. MongoDB always normalizes ``documents`` to a
fixed placeholder value, regardless of the number or contents of the
inserted documents.

> **Note:** 

   ``$queryStats`` does not collect query shape statistics for
   ``insert`` operations on :ref:`time series collections
   <manual-timeseries-collection>`.

.. _queryStats-delete-query-shape:

### delete Command Query Shape

.. versionadded:: 9.0

The following table describes the query shape properties for
``delete`` commands. ``$queryStats`` tracks query shape statistics
for each delete statement in the ``deletes`` array, not for the
top-level ``delete`` command as a whole.

``key.queryShape.limit`` reflects the ``limit`` field of the delete
statement, where ``0`` deletes all matching documents and ``1``
deletes a single document. It does not cap the number of query stats
entries.

> **Note:** 

   ``$queryStats`` does not collect query shape statistics for
   ``delete`` operations on :ref:`time series collections
   <manual-timeseries-collection>`.

### Supplemental Metrics

Query stats entries may contain a ``metrics.supplementalMetrics`` document that
provides additional information about your queries. 

.. _queryStats-vectorSearch:

### $vectorSearch Metrics

If your query shape contains `$vectorSearch`, ``$queryStats``
outputs the following supplemental metrics:

     
.. _queryStats-examples:

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      To run the examples in this section, start with the following data:

      .. code-block:: javascript

        db.products.insertMany(
          [
            { item: "card", qty: 15 },
            { item: "envelope", qty: 20 },
            { item: "stamps" , qty: 30 }
          ]
        )

      Then, run these commands:

      .. code-block:: javascript

        db.products.find( { item: "card" } )

        db.products.aggregate( [
            {
              $match: { qty: { $gt: 20 } }
            }
        ] )

      The following examples show the output of ``$queryStats`` using
      different types of data transformation:

      - `queryStats-example-untransformed`

      - `queryStats-example-transformed`

      The example ``$queryStats`` output in the following sections may vary
      based on the execution of other commands.

      .. _queryStats-example-untransformed:

      Untransformed Example

      Input:

      .. code-block:: javascript

        db.getSiblingDB("admin").aggregate( [
            { 
              $queryStats: { }
            }
        ] )

      Output:

      .. code-block:: javascript
        :copyable: false

        [
          {
            key: {
              queryShape: {
                cmdNs: { db: 'test', coll: 'products' },
                command: 'find',
                filter: { item: { '$eq': '?string' } }
              },
              client: {
                driver: { name: 'nodejs|mongosh', version: '5.1.0' },
                os: {
                  type: 'Darwin',
                  name: 'darwin',
                  architecture: 'arm64',
                  version: '22.6.0'
                },
                platform: 'Node.js v16.19.1, LE (unified)',
                version: '5.1.0|1.8.0',
                application: { name: 'mongosh 1.8.0' }
              },
              collectionType: 'collection'
            },
            keyHash: 'dsoJ+LHAru0z6MJ1/IygJnnLTrlpVYYmPnlmNZbZrLI=',
            queryShapeHash: "uxMLCvpiJ5N/IRqt4c28/0A8F01C8AA16CA805FF5C1A5737535F97E40C2A90CE91A82CCB7A74C7CCB9C48",
            metrics: {
              lastExecutionMicros: Long("4254"),
              execCount: Long("1"),
              totalExecMicros: {
                sum: Long("4254"),
                max: Long("4254"),
                min: Long("4254"),
                sumOfSquares: Decimal128("18096516")
              },
              firstResponseExecMicros: {
                sum: Long("4254"),
                max: Long("4254"),
                min: Long("4254"),
                sumOfSquares: Decimal128("18096516")
              },
              docsReturned: {
                sum: Long("1"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("1")
              },
              planningTimeMicros: {
                sum: Long("2150"),
                max: Long("2150"),
                min: Long("2150"),
                sumOfSquares: Decimal128("4622500")
              },
              costBasedRanker: {
                cardinalityEstimationMethods: {
                  Histogram: Long("0"),
                  Sampling: Long("0"),
                  Heuristics: Long("0"),
                  Mixed: Long("0"),
                  Metadata: Long("0"),
                  Code: Long("0")
                },
                nDocsSampled: {
                  sum: Long("0"),
                  max: Long("0"),
                  min: Long("0"),
                  sumOfSquares: Decimal128("0")
                }
              },
              firstSeenTimestamp: ISODate("2023-09-14T12:30:27.989Z"),
              latestSeenTimestamp: ISODate("2023-09-14T12:30:27.989Z")
            },
            asOf: Timestamp({ t: 1694695007, i: 0 })
          },
          {
            key: {
              queryShape: {
                cmdNs: { db: 'test', coll: 'products' },
                command: 'aggregate',
                pipeline: [
                  { '$match': { qty: { '$gt': '?number' } } }
                ]
              },
              apiVersion: '1',
              client: {
                driver: { name: 'nodejs|mongosh', version: '5.1.0' },
                os: {
                  type: 'Darwin',
                  name: 'darwin',
                  architecture: 'arm64',
                  version: '22.6.0'
                },
                platform: 'Node.js v16.19.1, LE (unified)',
                version: '5.1.0|1.8.0',
                application: { name: 'mongosh 1.8.0' }
              },
              collectionType: 'collection',
              cursor: { batchSize: '?number' }
            },
            keyHash: '2QLBfL0m1lliStdN4XvBjqVBtZQ6ffaB2L1pJ99twT8=',
            queryShapeHash: "uxMLCvpiJ5N/IRqt4c28/0A8F01C8AA16CA805FF5C1A5737535F97E40C2A90CE91A82CCB7A74C7CCB9C48",
            metrics: {
              lastExecutionMicros: Long("350"),
              execCount: Long("3"),
              totalExecMicros: {
                sum: Long("3084"),
                max: Long("2499"),
                min: Long("235"),
                sumOfSquares: Decimal128("6422726")
              },
              firstResponseExecMicros: {
                sum: Long("3084"),
                max: Long("2499"),
                min: Long("235"),
                sumOfSquares: Decimal128("6422726")
              },
              docsReturned: {
                sum: Long("3"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("3")
              },
              planningTimeMicros: {
                sum: Long("1850"),
                max: Long("850"),
                min: Long("420"),
                sumOfSquares: Decimal128("1252500")
              },
              costBasedRanker: {
                cardinalityEstimationMethods: {
                  Histogram: Long("0"),
                  Sampling: Long("0"),
                  Heuristics: Long("0"),
                  Mixed: Long("0"),
                  Metadata: Long("0"),
                  Code: Long("0")
                },
                nDocsSampled: {
                  sum: Long("0"),
                  max: Long("0"),
                  min: Long("0"),
                  sumOfSquares: Decimal128("0")
                }
              },
              firstSeenTimestamp: ISODate("2023-11-29T21:16:17.796Z"),
              latestSeenTimestamp: ISODate("2023-11-29T21:17:12.385Z")
            },
            asOf: Timestamp({ t: 1701292827, i: 0 })
          }
        ]

      .. _queryStats-example-transformed:

      Transformed Example

      Input:

      .. code-block:: javascript

        db.getSiblingDB("admin").aggregate( [
            {
              $queryStats: {
                  transformIdentifiers: {
                    algorithm: "hmac-sha-256" ,
                    hmacKey: BinData(8, "87c4082f169d3fef0eef34dc8e23458cbb457c3sf3n2")
                  }
                }
            }
          ] )

      Output:

      .. code-block:: javascript
        :copyable: false

        [
          {
            key: {
              queryShape: {
                cmdNs: {
                  db: 'Mtrt3iG7dsX5c5uCSIhSVlcu5qD3u3xx2EQnS1dJLxM=',
                  coll: '3oJE6AyOuf8h5NqWiXETxulFlPm3QUXbMnMjL2EqAU4='
                },
                command: 'find',
                filter: {
                  'VWVRow7Ure92ajRPfrpWiU8OtDeWcLePFIq0+tooBng=': { '$eq': '?string' }
                }
              },
              client: {
                driver: { name: 'nodejs|mongosh', version: '5.1.0' },
                os: {
                  type: 'Darwin',
                  name: 'darwin',
                  architecture: 'arm64',
                  version: '22.6.0'
                },
                platform: 'Node.js v16.19.1, LE (unified)',
                version: '5.1.0|1.8.0',
                application: { name: 'mongosh 1.8.0' }
              },
              collectionType: 'collection'
            },
            keyHash: 'q4vxam+wbk8tTrl8D0MDFH1LQAbI8fWspfkGKhEUROk=',
            queryShapeHash: "uxMLCvpiJ5N/IRqt4c28/0A8F01C8AA16CA805FF5C1A5737535F97E40C2A90CE91A82CCB7A74C7CCB9C48",
            metrics: {
              lastExecutionMicros: Long("4254"),
              execCount: Long("1"),
              keysExamined: { 
                sum: Int("5"),
                max: Long("5"),
                min: Long("5"),
                sumOfSquares: Decimal128("25") 
              },
              docsExamined: {
                sum: Long("1"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("1")
              },
              hasSortStage: {true: Long("0"), false: Long("1")},
              usedDisk: {true: Long("0"), false: Long("1")},
              fromMultiPlanner: {true: Long("0"), false: Long("1")},
              fromPlanCache: {true: Long("1"), false: Long("0")},
              totalExecMicros: {
                sum: Long("4254"),
                max: Long("4254"),
                min: Long("4254"),
                sumOfSquares: Decimal128("18096516")
              },
              firstResponseExecMicros: {
                sum: Long("4254"),
                max: Long("4254"),
                min: Long("4254"),
                sumOfSquares: Decimal128("18096516")
              },
              docsReturned: {
                sum: Long("1"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("1")
              },
              planningTimeMicros: {
                sum: Long("2150"),
                max: Long("2150"),
                min: Long("2150"),
                sumOfSquares: Decimal128("4622500")
              },
              costBasedRanker: {
                cardinalityEstimationMethods: {
                  Histogram: Long("0"),
                  Sampling: Long("0"),
                  Heuristics: Long("0"),
                  Mixed: Long("0"),
                  Metadata: Long("0"),
                  Code: Long("0")
                },
                nDocsSampled: {
                  sum: Long("0"),
                  max: Long("0"),
                  min: Long("0"),
                  sumOfSquares: Decimal128("0")
                }
              },
              firstSeenTimestamp: ISODate("2023-09-14T12:30:27.989Z"),
              latestSeenTimestamp: ISODate("2023-09-14T12:30:27.989Z")
            },
            asOf: Timestamp({ t: 1694695712, i: 0 })
          },
          {
            key: {
              queryShape: {
                cmdNs: {
                  db: 'Mtrt3iG7dsX5c5uCSIhSVlcu5qD3u3xx2EQnS1dJLxM=',
                  coll: '3oJE6AyOuf8h5NqWiXETxulFlPm3QUXbMnMjL2EqAU4='
                },
                command: 'aggregate',
                pipeline: [
                  {
                    '$match': {
                      'RVqrwNEPotzdKnma/T7s4YcgNvpqO29BMDoni2N4IMI=': { '$gt': '?number' }
                    }
                  }
                ]
              },
              apiVersion: '1',
              client: {
                driver: { name: 'nodejs|mongosh', version: '5.1.0' },
                os: {
                  type: 'Darwin',
                  name: 'darwin',
                  architecture: 'arm64',
                  version: '22.6.0'
                },
                platform: 'Node.js v16.19.1, LE (unified)',
                version: '5.1.0|1.8.0',
                application: { name: 'mongosh 1.8.0' }
              },
              collectionType: 'collection',
              cursor: { batchSize: '?number' }
            },
            keyHash: 'HEhpQTYB+/wVoHLkOkMd+EC2jguQlMJ1N/vTE7+b8Js=',
            queryShapeHash: "uxMLCvpiJ5N/IRqt4c28/0A8F01C8AA16CA805FF5C1A5737535F97E40C2A90CE91A82CCB7A74C7CCB9C48",
            metrics: {
              lastExecutionMicros: Long("350"),
              execCount: Long("3"),
              keysExamined: { 
                sum: Int("5"),
                max: Long("5"),
                min: Long("5"),
                sumOfSquares: Decimal128("25") 
              },
              docsExamined: {
                sum: Long("1"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("1")
              },
              hasSortStage: {true: Long("0"), false: Long("1")},
              usedDisk: {true: Long("0"), false: Long("1")},
              fromMultiPlanner: {true: Long("0"), false: Long("1")},
              fromPlanCache: {true: Long("1"), false: Long("0")}, 
              totalExecMicros: {
                sum: Long("3084"),
                max: Long("2499"),
                min: Long("235"),
                sumOfSquares: Decimal128("6422726")
              },
              firstResponseExecMicros: {
                sum: Long("3084"),
                max: Long("2499"),
                min: Long("235"),
                sumOfSquares: Decimal128("6422726")
              },
              docsReturned: {
                sum: Long("3"),
                max: Long("1"),
                min: Long("1"),
                sumOfSquares: Decimal128("3")
              },
              planningTimeMicros: {
                sum: Long("1850"),
                max: Long("850"),
                min: Long("420"),
                sumOfSquares: Decimal128("1252500")
              },
              costBasedRanker: {
                cardinalityEstimationMethods: {
                  Histogram: Long("0"),
                  Sampling: Long("0"),
                  Heuristics: Long("0"),
                  Mixed: Long("0"),
                  Metadata: Long("0"),
                  Code: Long("0")
                },
                nDocsSampled: {
                  sum: Long("0"),
                  max: Long("0"),
                  min: Long("0"),
                  sumOfSquares: Decimal128("0")
                }
              },
              firstSeenTimestamp: ISODate("2023-11-29T21:16:17.796Z"),
              latestSeenTimestamp: ISODate("2023-11-29T21:17:12.385Z")
            },
            asOf: Timestamp({ t: 1701293302, i: 0 })
          },
        ]

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$queryStats``

         .. replacement:: stage-specific-info

            Untransformed Example

         .. replacement:: method-description

            outputs untransformed runtime statistics about recorded queries

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start queryStats
         :end-before: //end queryStats
         :language: javascript
         :dedent: 2

      Transformed Example

      To return transformed query statistics, include the
      ``transformIdentifiers`` field in the pipeline stage: 

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start queryStatsTransformed
         :end-before: //end queryStatsTransformed
         :language: javascript
         :dedent: 2

## MongoDB Atlas Data Collection

MongoDB Atlas periodically uses ``$queryStats`` to collect anonymized
data about your queries, which helps improve MongoDB products. Your data
may also be used to make feature suggestions based on usage. MongoDB
retains the data it collects with ``$queryStats`` for four years.

When Atlas runs ``$queryStats`` on your deployment, it uses a unique
HMAC key per Atlas organization to transform your data and avoid
collecting sensitive information.

.. toctree::
   :titlesonly: 
   :hidden: 

   Toggle Log Output </reference/operator/aggregation/queryStats/toggle-logging>
