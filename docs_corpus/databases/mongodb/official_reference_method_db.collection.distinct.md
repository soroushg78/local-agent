=========================================

# db.collection.distinct() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/distinct/
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#distinct(java.lang.String,java.lang.Class)
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/quick-reference/#quick-reference
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/read/distinct/#distinct---method
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/read/distinct/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/read-operations/distinct/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/master/fundamentals/crud/read-operations/distinct/#distinct
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-distinct/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#distinct[C](fieldName:String,filter:org.mongodb.scala.bson.conversions.Bson)(implicitct:scala.reflect.ClassTag[C]):org.mongodb.scala.DistinctObservable[C]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/distinct/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/read/distinct/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/ruby-driver/current/crud/query/distinct/
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/usage-examples/distinct/
      :id: rust

## Definition

.. method:: db.collection.distinct(field, query, options)

   .. |dbcommand| replace:: `distinct` command

   Finds the distinct values for a specified field across a
   single collection or view and returns the unique results
   in an array.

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

## Syntax

This method takes the following parameters:

          

> **Note:** 

   Results must not be larger than the maximum :ref:`BSON size
   <limit-bson-document-size>`. If your results exceed the maximum
   BSON size, use the aggregation pipeline to retrieve distinct
   values using the `$group` operator, as described in
   :ref:`Retrieve Distinct Values with the Aggregation Pipeline
   <aggregation-group-distinct-values>`.

The following diagram shows an example
``distinct()`` call.

.. _distinct-method-options:

## Options

```javascript
{ collation: <document> }
```

## Behavior

In a :term:`sharded cluster`, the `distinct` command may return
:term:`orphaned documents <orphaned document>`.

For `time series collections`, the
``distinct`` command can't make efficient use of indexes. Instead, use a
`$group` aggregation to group documents by distinct values. For 
details, see `Time Series Limitations`.

.. _distinct-method-behavior-array:

### Array Fields

For an example, see `distinct-method-array`.

### Index Use

### Transactions

.. |operation| replace:: ``distinct()``

### Client Disconnection

### Replica Set Member State Restriction

.. |operations| replace:: `distinct`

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

The following examples use the ``movies`` collection in the
``sample_mflix`` database.

### Return Distinct Values for a Field

The following example returns distinct values for the ``type`` field:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-type-field.snippet.distinct-type-field.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-type-field-output.sh
   :language: javascript
```

### Return Distinct Values for an Embedded Field

The following example returns distinct values for the embedded
``imdb.rating`` field:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-embedded-field.snippet.distinct-embedded-field.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-embedded-field-output.sh
   :language: javascript
```

.. seealso::

   `document-dot-notation` for information on accessing fields
   within embedded documents

.. _distinct-method-array:

### Return Distinct Values for an Array Field

The following example returns distinct values for the ``genres``
array field:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-array-field.snippet.distinct-array-field.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-array-field-output.sh
   :language: javascript
```

For information on ``distinct()`` and array
fields, see the `Behavior` section.

### Specify Query with ``distinct``

The following example returns distinct values for the ``rated`` field
where ``year`` equals ``2000``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-with-query.snippet.distinct-with-query.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-with-query-output.sh
   :language: javascript
```

### Specify a Collation

A collection ``movieTitlesDemo`` has the following documents:

code-examples/tested/command-line/mongosh/reference/distinct/distinct-collation-setup.snippet.distinct-collation-setup.js
   :language: javascript
   :copyable: true

The following operation includes the `collation` option:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-collation.snippet.distinct-collation.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/distinct/distinct-collation-output.sh
   :language: javascript
```

For descriptions on the collation fields, see
`collation-document-fields`.
