========================================

# db.collection.explain() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/aggregation/#explain-aggregation-example
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/tutorials/aggregation/#explain-an-aggregation
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.Core.Operations.ExplainOperation.-ctor.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/1.25.4/mongoc_collection_find.html#the-explain-command
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/aggregation/#explain-an-aggregation
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/aggregation/#explain-an-aggregation
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/6.9/classes/FindCursor.html#explain
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/run-command/#example
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-explain/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/aggregation/#explain-an-aggregation
      :id: scala
   
   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-coroutine/mongodb-driver-kotlin-coroutine/com.mongodb.kotlin.client.coroutine/-aggregate-flow/explain.html?query=suspend%20fun%20%3CR%20:%20Any%3E%20explain(resultClass:%20Class%3CR%3E,%20verbosity:%20ExplainVerbosity?%20=%20null):%20R
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-aggregate-iterable/explain.html?query=fun%20%3CR%20:%20Any%3E%20explain(resultClass:%20Class%3CR%3E,%20verbosity:%20ExplainVerbosity?%20=%20null):%20R
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/ruby-driver/current/aggregation/#explain-an-aggregation
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/run-command/#command-example
      :id: rust

## Description

.. method:: db.collection.explain()

   .. |dbcommand| replace:: `explain` command

   Returns information on the query plan for the following methods:

   .. include:: /includes/fact-explain-methods-support

   Returns information on `~db.collection.mapReduce()`.

   To use `db.collection.explain()`, append one of the
   aforementioned methods to `db.collection.explain()`:

   .. code-block:: none

      db.collection.explain().<method(...)>

   For example,

   .. literalinclude:: /code-examples/tested/command-line/mongosh/reference/explain-method/remove.snippet.remove.js
      :language: javascript
      :copyable: true
      :category: usage example

   For more examples, see `explain-method-examples`. See also
   `db.collection.explain().help()`.

### Parameters

The `db.collection.explain()` method has the following
parameter:

> **Note:** 

   ``db.collection.explain()`` defaults to ``queryPlanner``,
   unlike the `explain` command, which defaults to
   ``allPlansExecution``.

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Required Access

To use ``explain``, you must have permission to run the underlying
command.

.. _explain-method-behavior:

## Behavior

> **Note:** 

   Using ``explain`` ignores all existing plan cache entries and prevents 
   the MongoDB query planner from creating a new plan cache entry.

.. _explain-method-verbosity:

.. _explain-method-queryPlanner:
.. _explain-method-executionStats:
.. _explain-method-allPlansExecution:

### Verbosity Modes

The behavior of `db.collection.explain()` and the amount of
information returned depend on the ``verbosity`` mode.

.. |explain| replace:: `db.collection.explain()`
.. |operation| replace:: method

### Explain and Write Operations

For write operations, `db.collection.explain()` returns
information about the write operation that would be performed but does
not actually modify the database.

.. versionchanged:: 9.0

   If you explain a write operation against a database that doesn't
   exist on a sharded cluster, the operation doesn't create the
   database.

### Restrictions

.. _explain-method-mechanics:

### ``explain()`` Mechanics

The `db.collection.explain()` method wraps the
`explain` command and is the preferred way to run
`explain`.

`db.collection.explain().find()` is similar to
`db.collection.find().explain()` with the
following key differences:

- The `db.collection.explain().find()` construct allows for the
  additional chaining of query modifiers. For list of query modifiers,
  see `db.collection.explain().find().help()`.

- The `db.collection.find().explain()` returns
  the ``explain()`` information on the query plan.
  

`db.collection.explain().aggregate()`
is equivalent to passing the 
`explain` option to
the `db.collection.aggregate()` method.

.. _explain-method-help:

### ``help()``

To see the list of operations supported by
`db.collection.explain()`, run:

```javascript
db.collection.explain().help()
```

`db.collection.explain().find()` 
returns a cursor, which allows for the chaining of query modifiers. 
To see the list of query modifiers supported by 
`db.collection.explain().find()` as 
well as cursor-related methods, run:

```javascript
db.collection.explain().find().help()
```

You can chain multiple modifiers to ``db.collection.explain().find()``.
For an example, see `explain-find-modifiers`.

### Sharded Clusters

.. versionadded:: 8.3

If you run ``db.collection.explain()`` against a database that does not exist on a
sharded cluster, the execution stage reaches the end-of-stream and the operation
does not create the database. For more information on end-of-stream execution
stats, see :data:`explain.executionStats.executionStages.isEOF`. 

.. _explain-collection-method-output:

## Output

|explain| operations can return information regarding:

- ``explainVersion``, the output format version (for example, ``"1"``).

- ``command``, which details the command being explained.

- ``queryShapeHash``, starting in MongoDB 8.0, which is a hexadecimal
  string with the hash of a :term:`query shape`. For details, see
  `query-shapes`, `explain-output-query-shape-hash`, and
  :data:`explain.queryShapeHash`.

- `queryPlanner`, which details the plan selected by the
  `query optimizer` and lists the rejected
  plans.

- `executionStats`, which details the execution of the winning
  plan and the rejected plans.

- `serverInfo`, which provides information on the
  MongoDB instance.

- ``serverParameters``, which details internal parameters.

The verbosity mode (i.e. ``queryPlanner``, ``executionStats``,
``allPlansExecution``) determines whether the results include
`executionStats` and whether `executionStats` includes data
captured during `plan selection`.

Explain output is limited by the maximum :limit:`Nested Depth for BSON
Documents`, which is 100 levels of nesting. Explain output that exceeds
the limit is truncated.

For details on the output, see `explain-results`.

.. _explain-method-examples:

## Examples

### ``queryPlanner`` Mode

By default, `db.collection.explain()` runs in
``"queryPlanner"`` verbosity mode.

The following example runs `db.collection.explain()` in
``"queryPlanner"`` verbosity mode to return the query planning information
for the specified `~db.collection.count()` operation:

code-examples/tested/command-line/mongosh/reference/explain-method/count-queryplanner.snippet.count-queryplanner.js
   :language: javascript
   :copyable: true
   :category: usage example

### ``executionStats``  Mode

The following example runs `db.collection.explain()` in
``"executionStats"`` verbosity mode
to return the query planning and execution information for the
specified `~db.collection.find()` operation:

code-examples/tested/command-line/mongosh/reference/explain-method/find-executionstats.snippet.find-executionstats.js
   :language: javascript
   :copyable: true
   :category: usage example

### ``allPlansExecution`` Mode

The following example runs `db.collection.explain()` in
``"allPlansExecution"`` verbosity mode.
`db.collection.explain()` returns the
:data:`~explain.queryPlanner` and :data:`~explain.executionStats` for
all considered plans for the specified
`~db.collection.findAndModify()` operation:

> **Note:** 

   The execution of this explain will *not* modify data but runs the
   query predicate of the update operation. For candidate plans,
   MongoDB returns the execution information captured during the
   `plan selection phase`.

code-examples/tested/command-line/mongosh/reference/explain-method/findandmodify-allplansexecution.snippet.findandmodify-allplansexecution.js
   :language: javascript
   :copyable: true
   :category: usage example

.. _explain-find-modifiers:

### Explain ``find()`` with Modifiers

`db.collection.explain().find()` 
construct allows for the chaining of query modifiers. For example, the 
following operation provides information on the 
`~db.collection.find()` method with
`~cursor.sort()` and `~cursor.hint()` query modifiers.

code-examples/tested/command-line/mongosh/reference/explain-method/find-with-modifiers.snippet.find-with-modifiers.js
   :language: javascript
   :copyable: true
   :category: usage example

For a list of query modifiers available, run the following in
`~bin.mongosh`:

```javascript
db.collection.explain().find().help()
```

### Access the ``explain()`` Results with ``finish()`` Method

The `db.collection.explain().find()` 
returns the ``explain()`` results. If run interactively in
`~bin.mongosh` you can use the ``.finish()`` method to 
access the query plan:

code-examples/tested/command-line/mongosh/reference/explain-method/find-finish.snippet.find-finish.js
   :language: javascript
   :copyable: true
   :category: usage example
