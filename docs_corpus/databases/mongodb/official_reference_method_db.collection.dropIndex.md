.. _collection-drop-index:

# db.collection.dropIndex() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/indexes/#remove-an-index
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#dropIndex(org.bson.conversions.Bson)
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/upcoming/fundamentals/indexes/#drop-a-search-index
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_drop_index.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/indexes/#remove-an-index
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/stable/api/pymongo/collection.html#pymongo.collection.Collection.drop_index
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/3.6/api/Collection.html#dropIndex
      :id: nodejs

   .. wayfinding-option:: https://pkg.go.dev/go.mongodb.org/mongo-driver/v2/mongo#IndexView.DropOne 
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/tutorial/indexes/#drop-indexes
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-scala-driver/2.0/scaladoc/org/mongodb/scala/MongoCollection.html#dropIndex(indexName:String):org.mongodb.scala.SingleObservable[org.mongodb.scala.Completed]
      :id: scala
   
   .. wayfinding-option:: https://mongodb.github.io/mongo-scala-driver/2.0/scaladoc/org/mongodb/scala/MongoCollection.html#dropIndex(indexName:String):org.mongodb.scala.SingleObservable[org.mongodb.scala.Completed]
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/work-with-indexes/#delete-a-single-index
      :id: kotlin-sync

   .. wayfinding-option:: https://www.rubydoc.info/gems/mongoid/3.1.6/Rails%2FMongoid:remove_indexes
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/indexes/#remove-an-index
      :id: rust

## Definition

.. method:: db.collection.dropIndex(index)

   .. |dbcommand| replace:: `dropIndexes` command

   Drops or removes the specified index from a collection. 
   
   .. note::

      - You cannot drop the default index on the ``_id`` field.
      
      - You cannot specify :method:`db.collection.dropIndex("*")
        <db.collection.dropIndex>` to drop all non-``_id`` indexes. Use
        `db.collection.dropIndexes()` instead.

   To get the index name or the index specification document for the
   `db.collection.dropIndex()` method, use the
   `db.collection.getIndexes()` method.

### Parameters

The `db.collection.dropIndex()` method takes the following
parameter:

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

.. |drop-index| replace:: `db.collection.dropIndex()`

Starting in MongoDB 8.3, |drop-index| is idempotent. If you specify
an index that does not exist, |drop-index| ignores the non-existent
index and completes successfully instead of returning an
``IndexNotFound`` error. In earlier versions, |drop-index| returns an
``IndexNotFound`` error if the specified index does not exist.

You can use |drop-index| to drop existing indexes on the same collection even if
there is a build in progress on another index. In earlier versions, attempting
to drop a different index during an in-progress index build results in a 
``BackgroundOperationInProgressForNamespace`` error.    

### Resource Locking

.. _dropIndex-method-index-builds:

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

## Example

In a ``pets`` collection, create a descending index on the ``cat`` field:

```javascript
db.pets.createIndex( { cat: -1 }, { name: "catIdx" } )
```

To see the indexes in the ``pets`` collection, run the
`~db.collection.getIndexes()` method:

```javascript
.. input::
   :language: javascript

   db.pets.getIndexes()

.. output::

   [
      { v: 2, key: { _id: 1 }, name: '_id_' },
      { v: 2, key: { cat: -1 }, name: 'catIdx' }
   ]
```

The single field index on the field ``cat`` has the user-specified name
of ``catIdx`` and the index specification document of
``{ "cat" : -1 }``.

To drop the index ``catIdx``, you can use either the index name:

```javascript
db.pets.dropIndex( "catIdx" )
```

Or you can use the index specification document ``{ "cat" : -1 }``:

```javascript
db.pets.dropIndex( { "cat" : -1 } )
```

The ``dropIndex`` command returns the number of indexes in the
collection prior to the command being run, and indicates whether the
command was successful:

```javascript
{ nIndexesWas: 2, ok: 1 }
```

To confirm that the index was dropped, run the ``getIndexes()`` method
again:

```javascript
.. input::
   :language: javascript

   db.pets.getIndexes()

.. output::

   [ { v: 2, key: { _id: 1 }, name: '_id_' } ]
```
