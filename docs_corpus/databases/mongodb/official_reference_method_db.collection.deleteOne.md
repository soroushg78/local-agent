==========================================

# db.collection.deleteOne() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/deleteOne/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/write-delete-documents/#delete-one-document
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/usage-examples/deleteOne/
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/write/delete/#delete-operations
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/delete/#delete-one-document
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/usage-examples/deleteOne/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/delete
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-deleteOne/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/write/delete/#delete-one-document
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/delete/#delete-documents
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/delete/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/crud/
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/delete/
      :id: rust

## Definition

.. method:: db.collection.deleteOne()

   Removes a single document from a collection.

   :returns:
      
      A document containing:

      - A boolean ``acknowledged`` as ``true`` if the operation ran with 
        :term:`write concern` or ``false`` if write concern was disabled    
      - ``deletedCount`` containing the number of deleted documents

## Compatibility

.. |operator-method| replace:: ``db.collection.deleteOne()``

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

``db.collection.deleteOne()`` has the following form:

```javascript
db.collection.deleteOne(
    <filter>,
    {
      writeConcern: <document>,
      collation: <document>,
      hint: <document|string>,
      maxTimeMS: <int>,
      let: <document>
    }
)
```

``db.collection.deleteOne()`` takes the following
parameters:

## Behavior

.. _deleteOne-deletion-order:

### Deletion Order

``deleteOne()`` deletes the first document that matches
the filter. Use a field that is part of a :term:`unique index` such as ``_id``
for precise deletions.

### Sharded Collections

To use ``deleteOne()`` on a sharded collection:

- If you only target one shard, you can use a partial shard key in the query 
  specification.
- You do not need to provide the :term:`shard key` or ``_id`` field in the query 
  specification, because ``deleteOne()`` inherently uses a limit of 1.

### Transactions

.. |operation| replace:: ``deleteOne()``

### Oplog Entries

If a ``db.collection.deleteOne()`` operation successfully deletes a
document, the operation adds an entry on the :term:`oplog` (operations
log). If the operation fails or does not find a document to delete, the
operation does not add an entry on the oplog. 

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. _deleteOne-example-delete-single-document:

### Delete a Single Document

The following operation deletes the first document where
``year`` is earlier than ``1910``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/delete-by-year.snippet.delete-by-year.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/delete-by-year-output.sh
   :language: javascript
```

### deleteOne() with a Timeout and Query Variables

The following operation deletes the first document where ``year``
is earlier than the ``cutoffYear`` variable and sets a time limit
of 3 seconds:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/delete-with-let.snippet.delete-with-let.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/delete-with-let-output.sh
   :language: javascript
```

.. _deleteOne-example-update-with-write-concern:

### deleteOne() with Write Concern

Given a three member replica set, the following operation specifies a
``w`` of ``majority`` and ``wtimeout`` of ``100``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/write-concern.snippet.write-concern.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/write-concern-output.sh
   :language: javascript
```

### Specify Collation

The following operation uses the `collation` option
with English locale and ``strength: 2``, which makes comparisons
case-insensitive. The filter ``title: "the dark knight"`` matches
the document with the title ``"The Dark Knight"`` in the collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/collation-delete.snippet.collation-delete.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/collation-delete-output.sh
   :language: javascript
```

.. _ex-deleteOne-hint:

### Specify ``hint`` for Delete Operations

Create indexes on the ``rated`` and ``metacritic`` fields:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/hint-create-index.js
   :language: javascript
   :category: usage example

The following delete operation explicitly hints to use the index
``{ rated: 1 }``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/hint-delete.snippet.hint-delete.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/hint-delete-output.sh
   :language: javascript
```

> **Note:** 

   If you specify an index that does not exist, the operation errors.

To view the indexes used, you can use the `$indexStats`
pipeline:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteOne/index-stats.snippet.index-stats.js
   :language: javascript
   :category: usage example

The ``accesses.ops`` field in the `$indexStats` output
indicates the number of operations that used the index.
