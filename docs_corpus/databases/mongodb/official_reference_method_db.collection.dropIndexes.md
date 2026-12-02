============================================

# db.collection.dropIndexes() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/indexes/#remove-an-index-using-a-wildcard-character
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#dropIndexes()
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.IMongoIndexManager-1.DropAll.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_drop_index.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/indexes/#remove-all-indexes
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/stable/api/pymongo/collection.html#pymongo.collection.Collection.drop_indexes
      :id: pymongo

   .. wayfinding-option::  https://mongodb.github.io/node-mongodb-native/6.9/classes/Collection.html#dropIndexes
      :id: nodejs

   .. wayfinding-option:: https://pkg.go.dev/go.mongodb.org/mongo-driver/v2/mongo#IndexView.DropAll
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/indexes/index-mgmt/#delete-all-indexes
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#dropIndexes():org.mongodb.scala.SingleObservable[Unit]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/indexes/#remove-an-index-using-a-wildcard-character
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/work-with-indexes/#delete-all-indexes
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/indexes/#index-management-rake-tasks
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/indexes/#remove-an-index
      :id: rust

## Definition

.. method:: db.collection.dropIndexes()

   .. |dbcommand| replace:: `dropIndexes` command

   Drops the specified index or indexes (except the index on the
   ``_id`` field and the last remaining shard key index) from a 
   collection.

   You can use the method to:

   - Drop all but the ``_id`` index from a collection.

     .. code-block:: javascript

        db.collection.dropIndexes()

   - Drop a specified index from a collection. To specify the index,
     you can pass the method either:
   
     - The index specification document (unless the index is a
       `text` index in which case, use the
       index name to drop):

       .. code-block:: javascript
    
          db.collection.dropIndexes( { a: 1, b: 1 } )

     - The index name:

       .. code-block:: javascript

          db.collection.dropIndexes( "a_1_b_1" )

       .. tip::

          To get the names of the indexes, use the
          `db.collection.getIndexes()` method.

   - Drop specified indexes from a collection. To specify multiple indexes to 
     drop, pass the method an array of index names:

     .. code-block:: javascript

        db.collection.dropIndexes( [ "a_1_b_1", "a_1", "a_1__id_-1" ] )

     If the array of index names includes a non-existent index, the
     method ignores the non-existent index and drops the remaining
     specified indexes.

     .. tip::

        To get the names of the indexes, use the
        `db.collection.getIndexes()` method.

### Parameters

The `db.collection.dropIndexes()` method takes the following
optional parameter:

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

## Behavior

.. |drop-index| replace:: `db.collection.dropIndexes()`

Starting in MongoDB 8.3, |drop-index| is idempotent. If you specify
an index that does not exist, |drop-index| ignores the non-existent
index and completes successfully instead of returning an
``IndexNotFound`` error. In earlier versions, |drop-index| returns an
``IndexNotFound`` error if the specified index does not exist.

Starting in MongoDB 6.0, |drop-index| raises an error if you attempt
to use it to remove the last remaining shard key compatible index. 
Passing ``"*"`` to |drop-index| drops all indexes except 
the ``_id`` index and the last remaining shard key compatible index, 
if one exists.

You can use |drop-index| to drop existing indexes on the same collection even if
there is a build in progress on another index. In earlier versions, attempting
to drop a different index during an in-progress index build results in a 
``BackgroundOperationInProgressForNamespace`` error.    

### Kill related queries only

### Resource Locking

### Index Names

Starting in MongoDB 8.3, if an array of index names includes a
non-existent index, |drop-index| ignores the non-existent index and
drops the remaining specified indexes.

### ``_id`` Index

You cannot drop the default index on the ``_id`` field.

### text Indexes

To drop a `text` index, specify the index name
instead of the index specification document.

.. _dropIndexes-method-index-builds:

### Stop In-Progress Index Builds

If an index specified to |drop-index| is still building, |drop-index| attempts 
to stop the in-progress build. Stopping an index build has the same effect as 
dropping the built index.

For replica sets, run |drop-index| on the :term:`primary`. 
The primary stops the index build and creates an associated 
"abortIndexBuild" :term:`oplog` entry. Secondaries which replicate
the "abortIndexBuild" oplog entry stop the in-progress index build and
discard the build job. See `index-build-process` for detailed
documentation on the index build process.

Use `currentOp` to identify the index builds associated with 
a `createIndexes` or `db.collection.createIndexes()`
operation. See `currentOp-cmd-index-creation` for an example.

### Hidden Indexes

MongoDB offers the ability to hide or unhide indexes from the query planner. 
By hiding an index from the planner, you can evaluate the potential impact of 
dropping an index without actually dropping the index. 

If after the evaluation, the user decides to drop the index, you
can drop the hidden index; i.e. you do not need to unhide it first to
drop it.

If, however, the impact is negative, the user can unhide the index
instead of having to recreate a dropped index. And because indexes are
fully maintained while hidden, the indexes are immediately available
for use once unhidden.

For more information on hidden indexes, see `/core/index-hidden`.
