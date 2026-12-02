===========================================

# db.collection.deleteMany() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/deleteMany/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/write-delete-documents/#delete-multiple-documents
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/usage-examples/deleteMany/
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/tutorial/#deleting-a-document
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/write/delete/#delete-operations
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/delete/#delete-multiple-documents
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/usage-examples/deleteMany/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/usage-examples/deleteMany/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-deleteMany/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/write/delete/#delete-multiple-documents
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

.. method:: db.collection.deleteMany()

   .. |dbcommand| replace:: `delete` command

   Removes all documents that match the ``filter`` from a collection.
   
   :returns:
      
     A document containing:
      
     - A boolean ``acknowledged`` as ``true`` if the operation ran with 
       :term:`write concern` or ``false`` if write concern was disabled
    
     - ``deletedCount`` containing the number of deleted documents

> **Note:** 

   If you are deleting all documents in a large collection, it may be faster 
   to drop the collection and recreate it. Before dropping the collection, 
   note all indexes on the collection. You must recreate any 
   `indexes` that existed in the original 
   collection. If the original collection was sharded, you must also 
   `shard` the recreated collection.

   For more information on dropping a collection, see 
   `db.collection.drop()`.

## Compatibility

.. |operator-method| replace:: ``db.collection.deleteMany()``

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

``db.collection.deleteMany()`` has the following
syntax:

```javascript
db.collection.deleteMany(
   <filter>,
   {
      writeConcern: <document>,
      collation: <document>,
      hint: <document>|<string>,
      maxTimeMS: <int>,
      let: <document>
   }
)
```

## Behavior

### Sharded Collections

.. |method| replace:: ``deleteMany()``

- If |method| is run outside a transaction, operations that target more 
  than one shard broadcast the operation to all shards in the cluster. 

- If |method| is run inside a transaction, operations that target more
  than one shard only target the relevant shards.

> **Note:** 
   
   Due to concurrent chunk migrations, |method| might run without deleting all 
   documents that match the specified filter. To ensure you delete all matching 
   documents, perform one of the following operations: 
   
   - Run the |method| method iteratively until the corresponding find query with 
     the same filter returns no documents.
     
   - Run |method| within a transaction. 
   
   - Schedule the `balancing window` 
     so chunk migrations only occur at specific times, and run any |method| 
     operations outside of the specified window. 

.. _deleteMany-delete-multiple-documents:

### Delete a Single Document

To delete a single document, use `db.collection.deleteOne()` instead. 

Alternatively, use a field that is a part of a :term:`unique index` such as 
``_id``. 

### Transactions

.. |operation| replace:: ``deleteMany()``

### Primary Node Failure

``deleteMany()`` deletes documents one at a time.
If the primary node fails during a ``deleteMany()``
operation, documents that were not yet deleted from secondary nodes are
not deleted from the collection.

### Oplog Entries

If a ``db.collection.deleteMany()`` operation successfully deletes one
or more documents, the operation adds an entry for each deleted document
on the :term:`oplog` (operations log). If the operation fails or does
not find any documents to delete, the operation does not add an entry on
the oplog. 

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. _deleteMany-example-delete-multiple-document:

### Delete Multiple Documents

The following operation deletes all documents where
``year`` is earlier than ``1910``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-by-year.snippet.delete-by-year.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-by-year-output.sh
   :language: javascript
```

Similarly, this operation deletes all documents where ``rated``
equals ``"G"`` and ``year`` is earlier than ``1950``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-by-rated-year.snippet.delete-by-rated-year.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-by-rated-year-output.sh
   :language: javascript
```

### deleteMany() with a Timeout and Query Variables

The following operation deletes all documents where ``year`` is earlier than the
``cutoffYear`` variable. The example also sets a time limit of 3 seconds:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-with-let.snippet.delete-with-let.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/delete-with-let-output.sh
   :language: javascript
```

.. _deleteMany-example-update-with-write-concern:

### deleteMany() with Write Concern

Given a three member replica set, the following operation specifies a
``w`` of ``majority`` and ``wtimeout`` of ``100``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/write-concern.snippet.delete-with-write-concern.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/write-concern-output.sh
   :language: javascript
```

If the acknowledgment takes longer than the ``wtimeout`` limit, MongoDB throws a
write concern error. 

### Specify Collation

The following operation uses the `collation` option with
English locale and ``strength: 2``. The filter ``rated: "g"`` matches documents
with ``rated: "G"`` stored in the collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/collation-delete.snippet.delete-with-collation.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/collation-delete-output.sh
   :language: javascript
```

.. _ex-deleteMany-hint:

### Specify ``hint`` for Delete Operations

Create indexes on the ``rated`` and ``metacritic`` fields:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/hint-create-index.snippet.hint-create-indexes.js
   :language: javascript
   :category: usage example

The following delete operation explicitly hints to use the index
``{ rated: 1 }``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/hint-delete.snippet.delete-with-hint.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/hint-delete-output.sh
   :language: javascript
```

> **Note:** 

   If you specify an index that does not exist, the operation errors.

To view the indexes used, you can use the `$indexStats`
pipeline:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.deleteMany/index-stats.snippet.index-stats.js
   :language: javascript
   :category: usage example

The ``accesses.ops`` field in the `$indexStats` output
indicates the number of operations that used the index.
