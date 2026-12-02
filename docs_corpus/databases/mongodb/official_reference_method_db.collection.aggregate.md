==========================================

# db.collection.aggregate() (mongosh method)

   

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/aggregation/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/aggregation/
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/aggregation/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/aggregation/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/aggregation/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-aggregate/
      :id: php
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/aggregate/
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/aggregation/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/aggregation/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/aggregation/
      :id: mongoid

   .. wayfinding-option:: https://motor.readthedocs.io/en/stable/api-asyncio/asyncio_motor_database.html#motor.motor_asyncio.AsyncIOMotorDatabase.aggregate
      :id: motor

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/aggregation/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/aggregation/
      :id: rust
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/tutorials/aggregation/
      :id: java-rs

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#a480f6d0f9986d43b1d17d6ed8876941d
      :id: cpp

## Definition

.. method:: db.collection.aggregate(pipeline, options)
   
   Calculates aggregate values for the data in a collection or a `view`.

   :returns:

      - A `cursor` for the documents produced by the final stage of
        the aggregation pipeline.

      - If the pipeline includes the ``explain`` option, the query returns 
        a document that provides details on the processing of the 
        aggregation operation.

      - If the pipeline includes the `$out` or
        `$merge` operators, the query returns an empty cursor.

## Compatibility

.. |operator-method| replace:: ``db.collection.aggregate()``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

``db.collection.aggregate()`` has the following form:

```javascript
db.collection.aggregate( <pipeline>, <options> )
```

### Parameters

``db.collection.aggregate()`` takes the following parameters:

## Behavior

### Error Handling

If an error occurs, the `~db.collection.aggregate()` helper
throws an exception.

### Cursor Behavior

In `~bin.mongosh`, if the ``aggregate()`` cursor is not
assigned to a variable using the ``var`` keyword,
`~bin.mongosh` automatically iterates the cursor up to
20 times. See
`/tutorial/iterate-a-cursor` for handling cursors in
`~bin.mongosh`.

Cursors returned from aggregation only supports cursor methods that
operate on evaluated cursors (i.e. cursors whose first batch has been
retrieved), such as the following methods:

.. hlist::
   :columns: 2

   * `cursor.hasNext()`
   * `cursor.next()`
   * `cursor.toArray()`
   * `cursor.forEach()`
   * `cursor.map()`
   * `cursor.objsLeftInBatch()`
   * `cursor.itcount()`
   * `cursor.pretty()`

For more information, see:

- `aggregation-pipeline`
- `/reference/aggregation`
- `/core/aggregation-pipeline-limits`
- `aggregate`

### Sessions

For cursors created inside a session, you cannot call
`getMore` outside the session.

Similarly, for cursors created outside of a session, you cannot call
`getMore` inside a session.

### Session Idle Timeout

For operations that return a cursor, if the cursor may be idle for
longer than 30 minutes, issue the operation within an explicit session
using `Mongo.startSession()` and periodically refresh the
session using the `refreshSessions` command. See
:limit:`Session Idle Timeout` for more information.

### Transactions

However, the following stages are not allowed within transactions:

- `$collStats`
- `$currentOp`
- `$indexStats`
- `$listLocalSessions`
- `$listSessions`
- `$out`
- `$merge`
- `$planCacheStats`

You also cannot specify the ``explain`` option.

.. |operation| replace:: ``aggregate()``

### Client Disconnection

For ``aggregate()`` operations that do not include the
`$out` or `$merge` stages:

### Query Settings

.. versionadded:: 8.0

You can use query settings to set index hints, set :ref:`operation
rejection filters <operation-rejection-filters>`, and other fields. The
settings apply to the `query shape` on the
entire cluster. The cluster retains the settings after shutdown.

The :term:`query optimizer` uses the query settings as an additional
input during query planning, which affects the plan selected to run the
query. You can also use query settings to block a query shape.

To add query settings and explore examples, see
`setQuerySettings`.

You can add query settings for `find`, `distinct`,
and `aggregate` commands.

Query settings have more functionality and are preferred over
deprecated `index filters`.

To remove query settings, use `removeQuerySettings`. To
obtain the query settings, use a `$querySettings` stage in an
aggregation pipeline.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

> **Note:** 

   Documents in the ``movies`` collection contain additional fields not 
   shown here.

```javascript
{ 
   title: 'The Shawshank Redemption', 
   year: 1994, 
   genres: [ 'Crime', 'Drama' ],
   runtime: 142,
   imdb: { rating: 9.3, votes: 1521105, id: 111161 },
   directors: [ 'Frank Darabont' ],
   cast: [ 'Tim Robbins', 'Morgan Freeman', 'Bob Gunton', 'William Sadler' ],
},
{ 
   title: 'The Godfather', 
   year: 1972, 
   genres: [ 'Crime', 'Drama' ], 
   runtime: 175,
   imdb: { rating: 9.2, votes: 1038358, id: 68646 },
   directors: [ 'Francis Ford Coppola' ],
   cast: [ 'Marlon Brando', 'Al Pacino', 'James Caan', 'Richard S. Castellano' ]
},
{ 
   title: 'Pulp Fiction',
   year: 1994, 
   genres: [ 'Crime', 'Drama' ], 
   runtime: 154,
   imdb: { rating: 8.9, votes: 1179033, id: 110912 },
   directors: [ 'Quentin Tarantino' ],
   cast: [ 'Tim Roth', 'Amanda Plummer', 'Laura Lovelace', 'John Travolta' ]
},
{ 
   title: 'Forrest Gump', 
   year: 1994, 
   genres: [ 'Drama', 'Romance' ], 
   runtime: 142,
   imdb: { rating: 8.8, votes: 1087227, id: 109830 },
   directors: [ 'Robert Zemeckis' ],
   cast: [ 'Tom Hanks', 'Rebecca Williams', 'Sally Field', 'Michael Conner Humphreys' ],
},
{ 
   title: 'Inception', 
   year: 2010, 
   genres: [ 'Action', 'Sci-Fi', 'Thriller' ], 
   runtime: 148,
   imdb: { rating: 8.8, votes: 1294646, id: 1375666 },
   directors: [ 'Christopher Nolan' ],
   cast: [ 'Leonardo DiCaprio', 'Joseph Gordon-Levitt', 'Ellen Page', 'Tom Hardy' ],
}
```

### Group by and Calculate a Sum

The following aggregation operation:

- Selects movies with an IMDB rating greater than 8.5
- Groups the matching movies by the ``year`` field
- Calculates the ``averageRating`` for each ``year`` from the average of the
  ``imdb.rating`` field
- Sorts the results by the ``averageRating`` field in descending order

code-examples/tested/command-line/mongosh/aggregation/pipelines/match-group-sort-limit/run-pipeline.snippet.match-group-sort-limit.js
   :language: javascript
   :category: usage example

The operation returns a cursor with the following documents:

code-examples/tested/command-line/mongosh/aggregation/pipelines/match-group-sort-limit/output.sh
   :language: json
   :copyable: false

`~bin.mongosh` iterates the returned cursor automatically
to print the results. See `/tutorial/iterate-a-cursor` for
handling cursors manually in `~bin.mongosh`.

.. _example-aggregate-method-explain-option:

### Return Information on Aggregation Pipeline Operation

The following example uses `db.collection.explain()` to view
detailed information regarding the execution plan of the aggregation
pipeline.

code-examples/tested/command-line/mongosh/aggregation/pipelines/explain/run-pipeline.snippet.agg-explain.js
   :language: javascript
   :category: usage example

The operation returns a document that details the processing of the
aggregation pipeline. For example, the document may show, among other
details, which index, if any, the operation used. [#agg-index-filters]_
If the ``movies`` collection is a sharded collection, the document
also shows the division of labor between the shards and the merge
operation, and for targeted queries, the targeted shards.

> **Note:** The intended readers of the ``explain`` output document are humans, and
   not machines, and the output format is subject to change between
   releases.

You can view more verbose explain output by passing the
``executionStats`` or ``allPlansExecution`` explain modes to the
`db.collection.explain()` method.

.. [#agg-index-filters] `index-filters` can affect the choice of index
   used. See `index-filters` for details.

.. _example-aggregate-method-external-sort:

### Interaction with ``allowDiskUseByDefault``

Pipeline stages that require more than 100 megabytes of memory to execute write 
temporary files to disk by default. These temporary files last for the duration 
of the pipeline execution and can influence storage space on your instance.

Individual ``find`` and ``aggregate`` commands can override the 
:parameter:`allowDiskUseByDefault` parameter by either:

- Using ``{ allowDiskUse: true }`` to allow writing temporary files out 
  to disk when ``allowDiskUseByDefault`` is set to ``false``

- Using ``{ allowDiskUse: false }`` to prohibit writing temporary files
  out to disk when ``allowDiskUseByDefault`` is set to ``true``

For more information, see `agg-pipeline-limits`.

.. _example-aggregate-method-initial-batch-size:

### Specify an Initial Batch Size

To specify an initial batch size for the cursor, use the following
syntax for the ``cursor`` option:

```javascript
cursor: { batchSize: <int> }
```

For example, the following aggregation operation specifies the
*initial* batch size of ``0`` for the cursor:

code-examples/tested/command-line/mongosh/aggregation/pipelines/batch-size/run-pipeline.snippet.agg-batch-size.js
   :language: javascript
   :category: usage example

The ``{ cursor: { batchSize: 0 } }`` document specifies the size of the
*initial* batch size and indicates an empty first batch. This quickly
returns a cursor or failure message without doing significant
server-side work.

To specify batch size for subsequent `getMore` operations,
use `~cursor.batchSize()` in mongosh or the ``batchSize``
field in the `getMore` command.

`~bin.mongosh` iterates the returned cursor automatically
to print the results. See `/tutorial/iterate-a-cursor` for
handling cursors manually in `~bin.mongosh`.

### Specify a Collation

The following aggregation operation returns titles of all French movies in the
``movies`` collection of the ``sample_mflix`` database and specifies the ``fr``
collation:

code-examples/tested/command-line/mongosh/aggregation/pipelines/collation/run-pipeline.snippet.collation-example.js
   :language: javascript
   :category: usage example

> **Note:** 

   .. include:: /includes/extracts/views-collation-agg.rst

For descriptions on the collation fields, see
`collation-document-fields`.

### Hint an Index

The ``movies`` collection in the ``sample_mflix`` database contains documents 
similar to these:

```javascript
{ 
   title: "The Shawshank Redemption", 
   year: 1994, rated: "R", 
   imdb: { rating: 9.3, votes: 1513145, id: 111161 }
},
{ 
   title: "The Godfather", 
   year: 1972, 
   rated: "R", 
   imdb: { rating: 9.2, votes: 1038358, id: 68646 }
},
{ 
   title: "The Dark Knight",
   year: 2008, rated: "PG-13", 
   imdb: { rating: 9, votes: 1495351, id: 468569 }
},
{ 
   title: "Forrest Gump",
   year: 1994, 
   rated: "PG-13", 
   imdb: { rating: 8.8, votes: 1087227, id: 109830 }
}
```

Assume the following indexes exist on the ``movies`` collection:

code-examples/tested/command-line/mongosh/aggregation/pipelines/hint/apply-index-one.snippet.agg-year-index.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/pipelines/hint/apply-index-two.snippet.agg-rated-index.js
   :language: javascript
   :category: usage example

The following aggregation operation includes the ``hint`` option to
force the usage of the specified index:

code-examples/tested/command-line/mongosh/aggregation/pipelines/hint/run-pipeline.snippet.agg-hint.js
   :language: javascript
   :category: usage example

### Override ``readConcern``

To override the default read concern level, use the ``readConcern``
option. The `getMore` command uses the ``readConcern`` level
specified in the originating `aggregate` command.

The following operation on the ``movies`` collection from the ``sample_mflix``
database specifies a `read concern` of 
:readconcern:`"majority"` to read the most recent copy of the data confirmed 
as having been written to a majority of the nodes.

> **Note:** 

   - .. include:: /includes/fact-aggregate-readConcern.rst

   - .. include:: /includes/fact-readConcern-most-recent-data-in-node.rst

code-examples/tested/command-line/mongosh/aggregation/pipelines/read-concern/run-pipeline.snippet.agg-read-concern.js
   :language: javascript
   :category: usage example
   

To ensure that a single thread can read its own writes, use
:readconcern:`"majority"` read concern and :writeconcern:`"majority"`
write concern against the primary of the replica set.

### Specify a Comment

The ``movies`` collection in the ``sample_mflix`` sample dataset contains 
documents similar to this one:

```javascript
{ 
   title: 'Forrest Gump', 
   year: 1994, 
   genres: [ 'Drama', 'Romance' ], 
   runtime: 142,
   imdb: { rating: 8.8, votes: 1087227, id: 109830 },
   directors: [ 'Robert Zemeckis' ],
   cast: [ 'Tom Hanks', 'Rebecca Williams', 'Sally Field', 'Michael Conner Humphreys' ],
}
```

The following aggregation operation finds movies created in 1994 and includes
the ``comment`` option to provide tracking information in the ``logs``,
the ``db.system.profile`` collection, and ``db.currentOp``.

code-examples/tested/command-line/mongosh/aggregation/pipelines/comment/run-pipeline.snippet.comment-agg.js
   :language: javascript
   :category: usage example

On a system with profiling enabled, you can then query the ``system.profile``
collection to see all recent similar aggregations, as shown below:

```javascript
db.system.profile.find( { "command.aggregate": "movies", "command.comment" : "match_three_movies_from_1994" } ).sort( { ts : -1 } ).pretty()
```

This will return a set of profiler results in the following format:

```javascript
{
  "op" : "command",
  "ns" : "video.movies",
  "command" : {
    "aggregate" : "movies",
    "pipeline" : [
      {
        "$match" : {
          "year" : 1994
        }
      },
      { "$limit": 3 }
    ],
    "comment" : "match_three_movies_from_1994",
    "cursor" : {

    },
    "$db" : "video"
  },
  ...
}
```

An application can encode any arbitrary information in the comment in order
to more easily trace or identify specific operations through the system.
For instance, an application might attach a string comment incorporating its
process ID, thread ID, client hostname, and the user who issued the command.

.. _db.collection.aggregate-let-example:

### Use Variables in ``let``

To define variables that you can access elsewhere in the command, use
the ``let`` option.

> **Note:** 

   To filter results using a variable in a pipeline `$match`
   stage, you must access the variable within the `$expr`
   operator.

The following example:

- Matches documents from the ``sample_mflix.movies`` collection where the 
  ``imdb.rating`` field is greater than 8.5, limited to three results
- Defines a ``minRating`` variable in ``let``, which is referenced in
  ``$gt`` as ``$$minRating``

code-examples/tested/command-line/mongosh/aggregation/pipelines/let-agg-method/run-pipeline.snippet.let-agg-method.js
   :language: javascript
   :category: usage example
