=================================================

# db.collection.renameCollection() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-sync/com/mongodb/client/MongoCollection.html#renameCollection(com.mongodb.client.ClientSession,com.mongodb.MongoNamespace)
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#renameCollection(com.mongodb.reactivestreams.client.ClientSession,com.mongodb.MongoNamespace)
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.IMongoDatabase.RenameCollection.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_rename.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/mongocxx-3.11.0/classmongocxx_1_1v__noabi_1_1collection.html#aa7567a35b0d8756743503c138731ed25
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/4.10.1/api/pymongo/collection.html#pymongo.collection.Collection.rename
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/6.9/classes/Db.html#renameCollection
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/run-command/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-rename/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/command/
      :id: scala
   
   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-coroutine/mongodb-driver-kotlin-coroutine/com.mongodb.kotlin.client.coroutine/-mongo-collection/rename-collection.html?query=suspend%20fun%20renameCollection(newCollectionNamespace:%20MongoNamespace,%20options:%20RenameCollectionOptions%20=%20RenameCollectionOptions())
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-collection/rename-collection.html?query=fun%20renameCollection(newCollectionNamespace:%20MongoNamespace,%20options:%20RenameCollectionOptions%20=%20RenameCollectionOptions())
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Contextual/Command.html#command-instance_method
      :id: mongoid

   .. wayfinding-option:: https://docs.rs/mongodb/3.1.0/mongodb/struct.Database.html#method.run_command
      :id: rust

## Definition

.. method:: db.collection.renameCollection(target, dropTarget)

   .. |dbcommand| replace:: `renameCollection` command

   Renames a collection. Provides a wrapper for the
   `renameCollection` :term:`database command`.

### Parameters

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

### Stable API Support

.. |stable-api-command| replace:: ``renameCollection``

Starting in MongoDB 8.1, |stable-api-command| is included in
`Stable API` V1. To use |stable-api-command| in the
Stable API, you must connect your driver to a deployment that is running
MongoDB 8.1 or greater.

## Behavior

The ``db.collection.renameCollection()`` method operates within a
collection by changing the metadata associated with a given collection.

Refer to the documentation `renameCollection` for additional
warnings and messages.

> **Note:** 

   The `db.collection.renameCollection()` method and
   `renameCollection` command invalidate open cursors. This creates
   an `invalidate event` for any existing
   `change streams` opened on the source or target
   collection, and also interrupts queries that are currently returning
   data from the renamed collection.

- The method has the following limitations:

  - ``db.collection.renameCollection()`` cannot move a collection
    between databases. Use `renameCollection` for these
    rename operations.

  - .. include:: /includes/extracts/views-unsupported-rename.rst

  - You cannot rename a collection to itself. If you try to rename a
    collection to itself an ``IllegalOperation`` error is thrown.

> **Note:** 

   Starting in MongoDB 9.0, you can use ``db.collection.renameCollection()`` on
   :term:`time series collections <time series collection>`.

### In-Progress Index Builds

The rename operation fails with a
``BackgroundOperationInProgressForNamespace`` error if an index build
is in progress on the source collection. The operation also fails if
an index build is in progress on the target collection and you specify
``dropTarget: true``.

To rename the collection, wait for the index build to finish and then
retry the operation. To check for in-progress index builds, use the
`db.currentOp()` method.

### Resource Locking in Sharded Clusters

.. versionchanged:: 5.0

When renaming a sharded or unsharded collection in a sharded cluster,
the source and target collections are exclusively locked on every shard.
Subsequent operations on the source and target collections must wait
until the rename operation completes.

For more information on locking in MongoDB, see `/faq/concurrency`.

### Resource Locking in Replica Sets

`~db.collection.renameCollection()` obtains an exclusive lock on
the source and target collections for the duration of the operation. All
subsequent operations on the collections must wait until
`~db.collection.renameCollection()` completes. 

### Interaction with ``mongodump``

A `~bin.mongodump` started with 
:option:`--oplog <mongodump.--oplog>` fails if a client issues
``db.collection.renameCollection()`` during the dump process. See
:option:`mongodump.--oplog` for more information.

## Example

Call the ``db.collection.renameCollection()`` method on a
collection object. For example:

```javascript
db.rrecord.renameCollection("record")
```

This operation will rename the ``rrecord`` collection to ``record``. If
the target name (i.e. ``record``) is the name of an existing collection,
then the operation will fail.
