===========================================

# db.collection.insertMany() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: java-sync

   .. wayfinding-option::  https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/insert-documents/#insert-multiple-documents
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_insert_many.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/write/insert/#insert-multiple-documents
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/insert/#insert-multiple-documents
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/write/insert/#insert-multiple-documents
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/write-ops/#insert-multiple-documents
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/insert/#insert-multiple-documents
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/crud/#standard
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/insert/#insert-multiple-documents
      :id: rust

## Definition

.. method:: db.collection.insertMany()

   .. |dbcommand| replace:: `insert` command

   Inserts multiple documents into a collection.

   :returns:

   A document containing:

   - An ``acknowledged`` boolean, set to ``true`` if the operation
     ran with :term:`write concern` or ``false`` if write concern
     was disabled

   - An ``insertedIds`` array, containing ``_id`` values for each
     successfully inserted document

## Compatibility

.. |operator-method| replace:: ``insertMany()``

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

``db.collection.insertMany()`` has the following
syntax:

```javascript
db.collection.insertMany(
   [ <document 1> , <document 2>, ... ],
   {
      writeConcern: <document>,
      ordered: <boolean>
   }
)
```

### Parameters

## Behaviors

Given an array of documents, ``insertMany()`` inserts each document in
the array into the collection. There is no limit to the number of
documents you can specify in the array.

### Execution of Operations

By default, documents are inserted in the order they are provided.

- If ``ordered`` is set to ``true`` and an insert fails, the server does 
  not continue inserting records. 

- If ``ordered`` is set to ``false`` and an insert fails, the server
  continues inserting records. Documents may be reordered by
  `~bin.mongod` to increase performance. Applications should not
  depend on ordering of inserts if using an unordered ``insertMany()``.

Executing an :method:`ordered
<db.collection.initializeOrderedBulkOp()>` list of operations on a
sharded collection will generally be slower than executing an
`unordered` list
since with an ordered list, each operation must wait for the previous
operation to finish.

### Batching

The driver batches documents specified in the ``insertMany()`` array
according to the :limit:`maxWriteBatchSize <Write Command Batch Limit
Size>`, which is 100,000 and cannot be modified. For example, if the
``insertMany()`` operation contains 250,000 documents, the driver
creates three batches: two with 100,000 documents and one with 50,000
documents.

> **Note:** 

   The driver only performs batching when using the high-level API. If
   you use `db.runCommand()` directly (for example, when writing
   a driver), MongoDB throws an error when attempting to execute a write
   batch that exceeds the ``maxWriteBatchSize`` limit.

If the error report for a single batch grows too large, MongoDB
truncates all remaining error messages. If there are at least two error
messages with size greater than ``1MB``, those messages are truncated.

The sizes and grouping mechanics are internal performance details and
are subject to change in future versions.

### Collection and ``_id`` Field Creation

.. |method| replace:: ``insertMany()``

If the collection does not exist, then |method| creates the collection.

If the document to insert does not specify an :term:`_id` field, then `~bin.mongod`
adds the ``_id`` field and assigns a unique
`ObjectId` for the document. Most
drivers create an ObjectId and insert the ``_id`` field, but the
`~bin.mongod` will create and populate the ``_id`` if the driver or
application does not.

If the document contains an ``_id`` field, the ``_id`` value must be
unique within the collection to avoid duplicate key error.

### Explainability

``insertMany()`` is not compatible with
`db.collection.explain()`.

### Error Handling

Inserts throw a ``BulkWriteError`` exception.

Excluding `write concern` errors, ordered 
operations stop after an error, while unordered operations continue to 
process any remaining write operations in the queue.

Write concern errors are displayed in the ``writeConcernErrors`` field, while
all other errors are displayed in the ``writeErrors`` field. If an error is
encountered, the number of successful write operations are displayed instead
of a list of inserted _ids. Ordered operations display the single error
encountered while unordered operations display each error in an array.

### Schema Validation Errors

If your collection uses :ref:`schema validation
<schema-validation-overview>` and has ``validationAction`` set to 
``error``, inserting an invalid document with ``insertMany()``
throws a ``writeError``. Documents that precede the invalid document 
in the ``documents`` array are written to the collection. The value of 
the ``ordered`` field determines if the remaining valid documents are 
inserted.

### Transactions

### Collection Creation in Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``insertMany()``

### Performance Consideration for Random Data

If an operation inserts a large amount of random data (for example,
hashed indexes) on an indexed field, insert performance may decrease.
Bulk inserts of random data create random index entries, which increase
the size of the index. If the index reaches the size that requires each
random insert to access a different index entry, the inserts result in a
high rate of WiredTiger cache eviction and replacement. When this
happens, the index is no longer fully in cache and is updated on disk,
which decreases performance.

To improve the performance of bulk inserts of random data on indexed
fields, you can either: 

- Drop the index, then recreate it after you insert the random data.
- Insert the data into an empty unindexed collection.

Creating the index after the bulk insert sorts the data in memory and
performs an ordered insert on all indexes. 

### Oplog Entries

MongoDB consolidates operations that insert multiple documents, such as 
``insertMany()`` or multiple ``insertOne()`` commands within 
a `db.collection.bulkWrite()` operation, into a single entry in the :term:`oplog`.
If the operation fails, the operation does not add an entry on the oplog. 

.. _insertMany-examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Insert Several Documents without Specifying an ``_id`` Field

The following example inserts three documents without ``_id`` fields
into the ``movies`` collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-without-id.snippet.insert-many-without-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-without-id-output.sh
   :language: javascript
```

Because the documents do not include ``_id``,
`~bin.mongod` creates and adds the ``_id`` field for each
document and assigns it a unique `ObjectId` value.

The ``ObjectId`` values are specific to the machine and time when the
operation is run. As such, your values may differ from those in the
example.

### Insert Several Document Specifying an ``_id`` Field

The following example inserts documents that specify the ``_id``
field into the ``movies`` collection. The value of ``_id`` must be
unique within the collection to avoid a duplicate key error:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-with-id.snippet.insert-many-with-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-with-id-output.sh
   :language: javascript
```

Inserting a duplicate value for any key that is part of a :term:`unique
index`, such as ``_id``, throws an exception. The following attempts to insert
a document with a ``_id`` value that already exists:

```javascript
try {
   db.movies.insertMany( [
      { _id: 13, title: "Inception", year: 2010 },
      { _id: 13, title: "The Dark Knight", year: 2008 },
      { _id: 14, title: "Interstellar", year: 2014 }
   ] );
} catch (e) {
   print (e);
}
```

Since ``_id: 13`` already exists, the following exception is thrown:

```javascript
BulkWriteError({
   "writeErrors" : [
      {
         "index" : 0,
         "code" : 11000,
         "errmsg" : "E11000 duplicate key error collection: sample_mflix.movies index: _id_ dup key: { : 13.0 }",
         "op" : {
            "_id" : 13,
            "title" : "The Dark Knight",
            "year" : 2008
         }
      }
   ],
   "writeConcernErrors" : [ ],
   "nInserted" : 1,
   "nUpserted" : 0,
   "nMatched" : 0,
   "nModified" : 0,
   "nRemoved" : 0,
   "upserted" : [ ]
})
```

Note that one document was inserted: the first document of ``_id: 13``
inserts successfully, but the second insert fails. The operation does not
insert the remaining documents in the queue.

With ``ordered`` set to ``false``, the insert operation continues with
any remaining documents.

### Unordered Inserts

The following attempts to insert multiple documents with ``_id`` field and
``ordered: false``. The array of documents contains two documents with
duplicate ``_id`` fields.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-unordered.snippet.insert-many-unordered.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertMany/insert-many-unordered-output.sh
   :language: javascript
```

Although the documents with ``title: "Interstellar"`` and
``title: "Ex Machina"`` fail to insert because of duplicate ``_id``
values, ``insertedCount`` shows that the remaining 5 documents insert
successfully.

.. _insertMany-using-write-concern:

### Using Write Concern

Given a three member replica set, the following operation specifies a
``w`` of ``majority`` and ``wtimeout`` of ``100``:

```javascript
try {
   db.movies.insertMany(
      [
         { _id: 15, title: "Forrest Gump", year: 1994 },
         { _id: 16, title: "Schindler's List", year: 1993 },
         { _id: 17, title: "Pulp Fiction", year: 1994 }
      ],
      { w: "majority", wtimeout: 100 }
   );
} catch (e) {
   print (e);
}
```

If the primary and at least one secondary acknowledge each write operation
within 100 milliseconds, it returns:

```javascript
{
  "acknowledged" : true,
  "insertedIds" : [
     ObjectId("562a94d381cb9f1cd6eb0e1a"),
     ObjectId("562a94d381cb9f1cd6eb0e1b"),
     ObjectId("562a94d381cb9f1cd6eb0e1c")
  ]
}
```

If the total time required for all required nodes in the replica set to
acknowledge the write operation is greater than ``wtimeout``,
the following ``writeConcernError`` is displayed when the ``wtimeout`` period
has passed.

This operation returns:

```javascript
WriteConcernError({
   "code" : 64,
   "errmsg" : "waiting for replication timed out",
   "errInfo" : {
     "wtimeout" : true,
     "writeConcern" : { 
       "w" : "majority",
       "wtimeout" : 100,
       "provenance" : "getLastErrorDefaults"
     }
   }
})
```
