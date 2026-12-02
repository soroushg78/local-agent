=====================================

# db.collection.drop() (mongosh method)

.. COMMENT Be sure to synchronize with the corresponding command.

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongodb-driver-sync/com/mongodb/client/MongoCollection.html#drop()
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/gridfs/GridFSBucket.html#drop()
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/database-collection/#drop-a-collection
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_drop.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/mongocxx-3.0.2/classmongocxx_1_1collection.html#a2e6f9689b531a0be1e5b202177bb163d
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/stable/api/pymongo/collection.html#pymongo.collection.Collection.drop
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/3.6/api/Collection.html#drop
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/blog/post/quick-start-golang--mongodb--how-to-delete-documents
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-drop/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-scala-driver/2.0/scaladoc/org/mongodb/scala/SingleObservable.html
      :id: scala
   
   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.1/apidocs/mongodb-driver-kotlin-coroutine/mongodb-driver-kotlin-coroutine/com.mongodb.kotlin.client.coroutine/-mongo-collection/drop.html
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/databases-collections/#drop-a-collection
      :id: kotlin-sync

   .. wayfinding-option:: https://www.rubydoc.info/gems/mongoid/2.8.1/Mongoid/Collection#drop-instance_method
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/database-collection/#drop-a-database
      :id: rust

## Definition

.. method:: db.collection.drop(<options>)

   .. |dbcommand| replace:: `drop` command

   Removes a collection or `view` from the
   database. The method also removes any indexes associated with the
   dropped collection. ``drop()`` is a wrapper around the
   `drop` command.

   :returns: ``true`` 

> **Note:** 

   If the specified collection does not exist, ``db.collection.drop()``
   still returns ``true``.

## Compatibility

.. |operator-method| replace:: ``db.collection.drop()``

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

The ``drop()`` method has the following form:

```javascript
db.collection.drop( { writeConcern: <document> } )
```

The ``drop()`` method takes an optional document with the following
field:

         

## Behavior

- The ``drop()`` method and `drop` command create an
  `invalidate event` for any
  `change streams` opened on the dropped
  collection.

- .. include:: /includes/extracts/4.4-changes-drop-in-progress-indexes.rst

- .. include:: /includes/extracts/zoned-sharding-drop-collection-change.rst

- .. include:: /includes/extracts/5.0-changes-drop-sharding.rst

- Starting in MongoDB 6.0, ``drop()`` drops the specified collection
  and any internal collections related to encrypted fields.

  .. important::

     The ``mongosh`` ``drop()`` method's behavior differs from the
     driver's ``drop`` method's behavior. The driver's connection
     must have automatic encryption enabled to drop both the specified
     collection and any internal collections related to encrypted
     fields. ``mongosh`` *always* drops the specified collection and
     any internal collections related to encrypted fields.

.. _sharding-drop-collections-same-name:

### Reusing Dropped Collection Names on Sharded Clusters

For a sharded cluster running **MongoDB 5.0 or later**,
no special action is required. Use the ``drop()`` method
and then create a new collection with the same name.

### Resource Locking

## Example

### Drop a Collection Using Default Write Concern

The following operation drops the ``students`` collection in the
current database.

```javascript
db.students.drop()
```

### Drop a Collection Using ``w: 1`` Write Concern

The following operation drops the ``students`` collection in the
current database. The operation uses the
:writeconcern:`1 <\<number\>>` write concern:

```javascript
db.students.drop( { writeConcern: { w: 1, j: true } } )
```
