==========================================

# db.collection.bulkWrite() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/bulkWrite/
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.28.0/api/MongoDB.Driver/MongoDB.Driver.MongoCollectionBase-1.BulkWrite.html
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/bulk-write/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/usage-examples/bulkWrite/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/usage-examples/bulkWrite/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-bulkWrite/
      :id: php
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/bulk-writes/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/bulkWrite/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://motor.readthedocs.io/en/stable/examples/bulk.html
      :id: motor

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/bulk-write/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/bulk/
      :id: rust
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/tutorials/bulk-writes/
      :id: java-rs

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#a875875114020cd4b7a8d3761aa46b612
      :id: cpp

> **Note:** New Bulk Write Command in MongoDB 8.0

   Starting in MongoDB 8.0, you can use the `Mongo.bulkWrite()`
   ``mongosh`` method to perform bulk writes across multiple databases and
   collections. To learn more about different bulk write methods and commands,
   see `bulk-write-operations`.

## Definition

.. method:: db.collection.bulkWrite()

   Performs multiple write operations on **one** collection, with controls for 
   order of execution.

   :returns:
      - A boolean ``acknowledged`` as ``true`` if the operation ran with
        :term:`write concern` or ``false`` if write concern was disabled.
      - A count for each write operation.
      - An array containing an ``_id`` for each successfully inserted or
        upserted documents.

## Compatibility

.. |operator-method| replace:: ``db.collection.bulkWrite()``

|operator-method| is available in deployments hosted in the following environments:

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

> **Note:** 

   You can't perform `bulk write` 
   operations in the `Atlas UI`. 
   To insert multiple documents, you must insert an array of documents.
   To learn more, see `atlas-ui-docs` in the Atlas documentation. 

## Syntax

The `~db.collection.bulkWrite()` method has the following form:

```javascript
db.collection.bulkWrite(
    [ <operation 1>, <operation 2>, ... ],
    {
      writeConcern : <document>,
      ordered : <boolean>
    }
)
```

### Parameters

The ``bulkWrite()`` method takes the following
parameters:

.. _bulkwrite-behavior:

## Behavior

``bulkWrite()`` takes an array of write operations and
executes each of them. By default operations are executed in order.
See `bulkwrite-write-operations-executionofoperations` for controlling
the order of write operation execution.

.. _bulkwrite-write-operations:

### Write Operations

.. _bulkwrite-write-operations-insertOne:

insertOne
+++++++++

Inserts a single document into the collection.

```javascript
db.collection.bulkWrite( [
   { insertOne : { "document" : <document> } }
] )
```

.. _bulkwrite-write-operations-updateOneMany:

updateOne and updateMany
++++++++++++++++++++++++

.. _bulkwrite-write-operations-replaceOne:

replaceOne
++++++++++

``replaceOne`` replaces a *single* document in the collection that matches the
filter. If multiple documents match, ``replaceOne`` will replace the *first*
matching document only.

```javascript
db.collection.bulkWrite([
   { replaceOne :
      {
         "filter" : <document>,
         "replacement" : <document>,
         "upsert" : <boolean>,
         "collation": <document>, 
         "hint": <document|string> 
      }
   }
] )
```

.. _bulkwrite-write-operations-deleteOneMany:

deleteOne and deleteMany
++++++++++++++++++++++++

.. _bulkwrite-write-operations-id:

### ``_id`` Field

If the document does not specify an :term:`_id` field, then `~bin.mongod`
adds the ``_id`` field and assign a unique
`ObjectId` for the document before inserting or upserting it.
Most drivers create an ObjectId and insert the ``_id`` field, but the
`~bin.mongod` will create and populate the ``_id`` if the driver or
application does not.

If the document contains an ``_id`` field, the ``_id`` value must be
unique within the collection to avoid duplicate key error.

Update or replace operations cannot specify an ``_id`` value that differs
from the original document.

.. _bulkwrite-write-operations-executionofoperations:

### Execution of Operations

The ``ordered`` parameter controls whether operations execute serially or in any order.

With ``ordered : true`` (default), operations execute serially. If an error occurs,
subsequent operations are not executed.

With ``ordered : false``, operations may execute in parallel. All operations without
errors are completed even if some operations fail.

The number of operations in each group cannot exceed the value of
the :limit:`maxWriteBatchSize <Write Command Batch Limit Size>` of
the database. The default value of ``maxWriteBatchSize`` is 
``100,000``. This value is shown in the 
:data:`hello.maxWriteBatchSize` field.

This limit prevents issues with oversized error messages. If a group
exceeds this :limit:`limit <Write Command Batch Limit Size>`,
the client driver divides the group into smaller groups with counts
less than or equal to the value of the limit. For example, with the
``maxWriteBatchSize`` value of ``100,000``, if the queue consists of
``200,000`` operations, the driver creates 2 groups, each with
``100,000`` operations.

> **Note:** 

   The driver only divides the group into smaller groups when using
   the high-level API. If using `db.runCommand()` directly
   (for example, when writing a driver), MongoDB throws an error when
   attempting to execute a write batch which exceeds the limit.

If the error report for a single batch grows too large, MongoDB 
truncates all remaining error messages to the empty string. If there 
are at least two error messages with total size greater than ``1MB``, 
they are trucated.

The sizes and grouping mechanics are internal performance details and
are subject to change in future versions.

Executing an :method:`ordered
<db.collection.initializeOrderedBulkOp()>` list of operations on a
sharded collection will generally be slower than executing an
`unordered` list
since with an ordered list, each operation must wait for the previous
operation to finish.

### Capped Collections

``bulkWrite()`` has restrictions on :term:`capped collections <capped collection>`:

- ``updateOne`` and ``updateMany`` throw a ``WriteError`` if the update increases
  the document size.
- ``replaceOne`` throws a ``WriteError`` if the replacement document is larger than
  the original.
- ``deleteOne`` and ``deleteMany`` throw a ``WriteError`` on capped collections.

.. |operation| replace:: ``bulkWrite()``

.. _bulkWrite-error-handling:

### Error Handling

``bulkWrite()`` throws a ``BulkWriteError``
exception on errors. See `bulkwrite-error-handling-txn`.

Excluding `write concern` errors, ordered operations
stop after an error, while unordered operations continue to process any
remaining write operations in the queue, unless when run inside a
transaction. See `bulkwrite-error-handling-txn`.

Write concern errors are displayed in the ``writeConcernErrors`` field, while
all other errors are displayed in the ``writeErrors`` field. If an error is
encountered, the number of successful write operations are displayed instead
of the inserted ``_id`` values. Ordered operations display the single error
encountered while unordered operations display each error in an array.

Schema Validation Errors
++++++++++++++++++++++++

If your collection uses :ref:`schema validation
<schema-validation-overview>` and has ``validationAction`` set to 
``error``, inserting an invalid document or updating a document with
invalid values throws an error. Operations preceding the invalid 
operation in the ``operations`` array are executed and written to the 
collection. The ``ordered`` field determines if the remaining 
operations are executed.

### Transactions

Inserts and Upserts within Transactions
+++++++++++++++++++++++++++++++++++++++

Write Concerns and Transactions
+++++++++++++++++++++++++++++++

.. _bulkwrite-error-handling-txn:

Error Handling inside Transactions
++++++++++++++++++++++++++++++++++

## Examples

.. _bulkwrite-example-bulk-write-operation:

### Ordered Bulk Write Example

It is important that you understand ``bulkWrite()``
operation ordering and error handling. By default,
``bulkWrite()`` runs an ordered list of operations:

- Operations run serially.
- If an operation has an error, that operation and any following
  operations are not run.
- Operations listed before the error operation are completed.

The ``bulkWrite()`` examples use the ``pizzas``
collection:

```javascript
db.pizzas.insertMany( [
   { _id: 0, type: "pepperoni", size: "small", price: 4 },
   { _id: 1, type: "cheese", size: "medium", price: 7 },
   { _id: 2, type: "vegan", size: "large", price: 8 }
] )
```

The following `db.collection.bulkWrite()` example runs
the following operations on the ``pizzas`` collection:

- Adds two documents using ``insertOne``.
- Updates a document using ``updateOne``.
- Deletes a document using ``deleteOne``.
- Replaces a document using ``replaceOne``.

```javascript
try {
   db.pizzas.bulkWrite( [
      { insertOne: { document: { _id: 3, type: "beef", size: "medium", price: 6 } } },
      { insertOne: { document: { _id: 4, type: "sausage", size: "large", price: 10 } } },
      { updateOne: {
         filter: { type: "cheese" },
         update: { $set: { price: 8 } }
      } },
      { deleteOne: { filter: { type: "pepperoni"} } },
      { replaceOne: {
         filter: { type: "vegan" },
         replacement: { type: "tofu", size: "small", price: 4 }
      } }
   ] )
} catch( error ) {
   print( error )
}
```

Example output, which includes a summary of the completed operations:

```javascript
{
   acknowledged: true,
   insertedCount: 2,
   insertedIds: { '0': 3, '1': 4 },
   matchedCount: 2,
   modifiedCount: 2,
   deletedCount: 1,
   upsertedCount: 0,
   upsertedIds: {}
}
```

If the collection already contained a document with an ``_id`` of ``4``
before running the previous ``bulkWrite()``
example, the following duplicate key exception is returned for the
second ``insertOne`` operation:

```javascript
writeErrors: [
   WriteError {
      err: {
         index: 1,
         code: 11000,
         errmsg: 'E11000 duplicate key error collection: test.pizzas index: _id_ dup key: { _id: 4 }',
         op: { _id: 4, type: 'sausage', size: 'large', price: 10 }
      }
   }
],
result: BulkWriteResult {
   result: {
      ok: 1,
      writeErrors: [
         WriteError {
            err: {
               index: 1,
               code: 11000,
               errmsg: 'E11000 duplicate key error collection: test.pizzas index: _id_ dup key: { _id: 4 }',
               op: { _id: 4, type: 'sausage', size: 'large', price: 10 }
            }
         }
      ],
      writeConcernErrors: [],
      insertedIds: [ { index: 0, _id: 3 }, { index: 1, _id: 4 } ],
      nInserted: 1,
      nUpserted: 0,
      nMatched: 0,
      nModified: 0,
      nRemoved: 0,
      upserted: []
   }
}
```

Because the ``bulkWrite()`` example is ordered,
only the first ``insertOne`` operation is completed.

To complete all operations that do not have errors, run
``bulkWrite()`` with ``ordered`` set to ``false``.
For an example, see the following section.

.. _bulkwrite-example-unordered-bulk-write:

### Unordered Bulk Write Example

To specify an unordered ``bulkWrite()``, set
``ordered`` to ``false``.

In an unordered ``bulkWrite()`` list of operations:

- Operations can run in parallel (not guaranteed). For details. See
  `bulk-write-operations-ordered-vs-unordered`.
- Operations with errors are not completed.
- All operations without errors are completed.

Continuing the ``pizzas`` collection example, drop and recreate the
collection:

```javascript
db.pizzas.insertMany( [
   { _id: 0, type: "pepperoni", size: "small", price: 4 },
   { _id: 1, type: "cheese", size: "medium", price: 7 },
   { _id: 2, type: "vegan", size: "large", price: 8 }
] )
```

In the following example:

- ``bulkWrite()`` runs unordered operations on
  the ``pizzas`` collection.
- The second ``insertOne`` operation has the same ``_id`` as the first
  ``insertOne``, which causes a duplicate key error.

```javascript
try {
   db.pizzas.bulkWrite( [
      { insertOne: { document: { _id: 3, type: "beef", size: "medium", price: 6 } } },
      { insertOne: { document: { _id: 3, type: "sausage", size: "large", price: 10 } } },
      { updateOne: {
         filter: { type: "cheese" },
         update: { $set: { price: 8 } }
      } },
      { deleteOne: { filter: { type: "pepperoni"} } },
      { replaceOne: {
         filter: { type: "vegan" },
         replacement: { type: "tofu", size: "small", price: 4 }
      } }
   ],
   { ordered: false } )
} catch( error ) {
   print( error )
}
```

Example output, which includes the duplicate key error and a summary of
the completed operations:

```javascript
writeErrors: [
   WriteError {
      err: {
         index: 1,
         code: 11000,
         errmsg: 'E11000 duplicate key error collection: test.pizzas index: _id_ dup key: { _id: 3 }',
         op: { _id: 3, type: 'sausage', size: 'large', price: 10 }
      }
   }
],
result: BulkWriteResult {
   result: {
      ok: 1,
      writeErrors: [
         WriteError {
            err: {
               index: 1,
               code: 11000,
               errmsg: 'E11000 duplicate key error collection: test.pizzas index: _id_ dup key: { _id: 3 }',
               op: { _id: 3, type: 'sausage', size: 'large', price: 10 }
            }
         }
      ],
      writeConcernErrors: [],
      insertedIds: [ { index: 0, _id: 3 }, { index: 1, _id: 3 } ],
      nInserted: 1,
      nUpserted: 0,
      nMatched: 2,
      nModified: 2,
      nRemoved: 1,
      upserted: []
   }
}
```

The second ``insertOne`` operation fails because of the duplicate key
error. In an unordered ``bulkWrite()``, any
operation without an error is completed.

.. _bulkwrite-write-concern-errors-in-sharded-clusters:

### Write Concern Errors in Sharded Clusters

.. |cmd| replace:: ``bulkWrite()``

.. versionchanged:: 8.1.2

When |cmd| executes on :program:`mongos` in a sharded cluster, a ``writeConcernError`` is 
always reported in the response, even when one or more other errors occur. 
In previous releases, other errors sometimes caused |cmd| to not report write concern errors.

For example, if a document fails validation, triggering a ``DocumentValidationFailed`` error,
and a write concern error also occurs, both the ``DocumentValidationFailed`` error and the 
``writeConcernError`` are returned in the top-level field of the response.

.. _bulkwrite-example-bulk-write-with-write-concern:

### Bulk Write with Write Concern Example

Continuing the ``pizzas`` collection example, drop and recreate the
collection:

```javascript
db.pizzas.insertMany( [
   { _id: 0, type: "pepperoni", size: "small", price: 4 },
   { _id: 1, type: "cheese", size: "medium", price: 7 },
   { _id: 2, type: "vegan", size: "large", price: 8 }
] )
```

The following ``bulkWrite()`` example runs
operations on the ``pizzas`` collection and sets a ``"majority"``
`write concern` with a 100 millisecond :ref:`timeout
<wc-wtimeout>`:

```javascript
try {
   db.pizzas.bulkWrite( [
      { updateMany: {
         filter: { size: "medium" },
         update: { $inc: { price: 0.1 } }
      } },
      { updateMany: {
         filter: { size: "small" },
         update: { $inc: { price: -0.25 } }
      } },
      { deleteMany: { filter: { size: "large" } } },
      { insertOne: {
         document: { _id: 4, type: "sausage", size: "small", price: 12 }
      } } ],
      { writeConcern: { w: "majority", wtimeout: 100 } }
   )
} catch( error ) {
   print( error )
}
```

If the time for the majority of replica set members to acknowledge the
operations exceeds ``wtimeout``, the example returns a write concern
error and a summary of completed operations:

```javascript
result: BulkWriteResult {
   result: {
      ok: 1,
      writeErrors: [],
      writeConcernErrors: [
         WriteConcernError {
            err: {
               code: 64,
               codeName: 'WriteConcernTimeout',
               errmsg: 'waiting for replication timed out',
               errInfo: { wtimeout: true, writeConcern: [Object] }
            }
         }
      ],
      insertedIds: [ { index: 3, _id: 4 } ],
      nInserted: 0,
      nUpserted: 0,
      nMatched: 2,
      nModified: 2,
      nRemoved: 0,
      upserted: [],
      opTime: { ts: Timestamp({ t: 1660329086, i: 2 }), t: Long("1") }
   }
}
```
