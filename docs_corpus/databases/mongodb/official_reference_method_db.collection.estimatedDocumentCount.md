=======================================================

# db.collection.estimatedDocumentCount() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/count/
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#estimatedDocumentCount()
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/read-operations/count/#estimated-count
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_estimated_document_count.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/read/count/#retrieve-an-estimated-count
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/read/count/#retrieve-an-estimated-count
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/crud/query/count/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/read-operations/count/#estimated-count
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/read/count/#retrieve-an-estimated-count 
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#estimatedDocumentCount():org.mongodb.scala.SingleObservable[Long]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/count/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/read/count/#retrieve-an-estimated-count
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/queries/#additional-query-methods
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/usage-examples/count/
      :id: rust

## Definition

.. method:: db.collection.estimatedDocumentCount(options)

   .. |dbcommand| replace:: :data:`~collStats.count` field returned by the
      `collStats` command

   Returns the count of all documents in a collection or view. 

   .. code-block:: javascript

      db.collection.estimatedDocumentCount( <options> )

### Parameters

## Fields

The ``options`` document can contain the following:

## Compatibility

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

## Behavior

### Mechanics

`db.collection.estimatedDocumentCount()` does not take a query
filter and instead uses metadata to return the count for a collection.

For a `view`:

- There is no metadata.

- The document count is calculated by executing the :ref:`aggregation
  pipeline <aggregation-pipeline>` in the view definition.

- There is no fast estimated document count.

### Sharded Clusters

On a sharded cluster, the resulting count will not correctly filter out
:term:`orphaned documents <orphaned document>`.

.. _estimated-document-count-unclean-shutdown:

### Unclean Shutdown

This section only applies to collections.

After an unclean shutdown, the count may be incorrect.

After an unclean shutdown of a `~bin.mongod` using the :doc:`Wired Tiger
</core/wiredtiger>` storage engine, |opt| statistics reported by
|cmd| may be inaccurate.

The amount of drift depends on the number of insert, update, or delete
operations performed between the last :ref:`checkpoint
<storage-wiredtiger-checkpoints>` and the unclean shutdown. Checkpoints
usually occur every 60 seconds. However, `~bin.mongod` instances running
with non-default :option:`--syncdelay <mongod --syncdelay>` settings may have more or less frequent
checkpoints.

Run `validate` on each collection on the `~bin.mongod`
to restore statistics after an unclean shutdown.

After an unclean shutdown:

- `validate` updates the :ref:`count statistic
  <collstat-count>` in the `collStats` :ref:`output
  <collStats-output>` with the latest value.

- Other statistics like the number of documents inserted or removed in
  the `collStats` `output` are
  estimates.

.. |cmd| replace:: `db.collection.estimatedDocumentCount()`
.. |opt| replace:: count

.. |operation| replace:: `db.collection.estimatedDocumentCount()`

### Client Disconnection

### Count and Transactions

When you use |countMethod| in a transaction, the resulting count will 
not filter out any uncommitted `multi-document transactions`.

.. |countMethod| replace:: `db.collection.estimatedDocumentCount()`

## Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The following example uses
`db.collection.estimatedDocumentCount` to retrieve the count of
all documents in the ``movies`` collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.estimatedDocumentCount/estimated-document-count.snippet.estimated-document-count.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.estimatedDocumentCount/estimated-document-count-output.sh
   :language: javascript
```

.. seealso::

   - `db.collection.countDocuments()`
   - `count`
   - `collStats pipeline stage with the count`
     option
