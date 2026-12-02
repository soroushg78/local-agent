==================================================

# db.collection.findOneAndDelete() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/write-operations/delete/#find-and-delete-a-document
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#findOneAndDelete(org.bson.conversions.Bson)
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.IMongoCollectionExtensions.FindOneAndDelete.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_delete_one.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#a37bb101d650aa25d32e585f50e1c2c2f
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/4.8.0/api/pymongo/collection.html#pymongo.collection.Collection.find_one_and_delete
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/compound-operations/#built-in-methods
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/compound-operations/#find-and-delete
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-findOneAndDelete/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#findOneAndDelete(clientSession:org.mongodb.scala.ClientSession,filter:org.mongodb.scala.bson.conversions.Bson,options:org.mongodb.scala.model.FindOneAndDeleteOptions):org.mongodb.scala.SingleObservable[TResult]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/delete/#find-and-delete-a-document
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-collection/find-one-and-delete.html?query=fun%20findOneAndDelete(clientSession:%20ClientSession,%20filter:%20Bson,%20options:%20FindOneAndDeleteOptions%20=%20FindOneAndDeleteOptions()):%20T?
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Contextual/Mongo.html#find_one_and_delete-instance_method
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/compound-operations/#find-and-delete-a-document
      :id: rust

## Definition

.. method:: db.collection.findOneAndDelete( filter, options )

   .. |dbcommand| replace:: `delete` command
   
   Deletes a single document based on the ``filter`` and 
   ``sort`` criteria, returning the deleted document.
   
   :returns: Returns the deleted document.

## Syntax

The `~db.collection.findOneAndDelete()` method has the following 
form:

```none
db.collection.findOneAndDelete(
   <filter>,
   {
      writeConcern: <document>,
      projection: <document>,
      sort: <document>,
      maxTimeMS: <number>,
      collation: <document>
   }
)
```

### Parameters

The `~db.collection.findOneAndDelete()` method takes the following
parameters:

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

### Document Match

`~db.collection.findOneAndDelete()` deletes the first matching 
document in the collection that matches the ``filter``. 
The ``sort`` parameter can be used to influence which document is deleted.

### Projection

The ``projection`` parameter takes a document in the following form:

```javascript
{ field1: <value>, field2: <value> ... }
```

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

For more information on projection, see also:

- `read-operations-projection`

.. _method-findOneAndDelete-sharded-collection:

### Sharded Collections

### Transactions

.. |operation| replace:: `db.collection.findOneAndDelete()`

### Oplog Entries

If a ``db.collection.findOneAndDelete()`` operation successfully deletes
a document, the operation adds an entry on the :term:`oplog` (operations
log). If the operation fails or does not find a document to delete, the
operation does not add an entry on the oplog. 

.. _findOneAndDelete-examples:

## Examples

.. _findOneAndDelete-example-replace-document:

### Delete A Document

The ``scores`` collection contains documents similar to the following:

```javascript
db.scores.insertMany( [
   { _id: 6305, name : "A. MacDyver", "assignment" : 5, "points" : 24 },
   { _id: 6308, name : "B. Batlock", "assignment" : 3, "points" : 22 },
   { _id: 6312, name : "M. Tagnum", "assignment" : 5, "points" : 30 },
   { _id: 6319, name : "R. Stiles", "assignment" : 2, "points" : 12 },
   { _id: 6322, name : "A. MacDyver", "assignment" : 2, "points" : 14 },
   { _id: 6234, name : "R. Stiles", "assignment" : 1, "points" : 10 }
] )
```

The following operation finds the first document where ``name : M. Tagnum`` 
and deletes it:

```javascript
db.scores.findOneAndDelete( 
   { "name" : "M. Tagnum" }
)
```

The operation returns the *original* document that has been deleted:

```javascript
{ _id: 6312, name: "M. Tagnum", "assignment" : 5, "points" : 30 }
```

.. _delete-a-document-using-writeconcern:

### Delete A Document Using WriteConcern

The ``scores`` collection contains documents similar to the following:

```javascript
db.scores.insertMany( [
   { _id: 6305, name : "A. MacDyver", "assignment" : 5, "points" : 24 },
   { _id: 6308, name : "B. Batlock", "assignment" : 3, "points" : 22 },
   { _id: 6312, name : "M. Tagnum", "assignment" : 5, "points" : 30 },
   { _id: 6319, name : "R. Stiles", "assignment" : 2, "points" : 12 },
   { _id: 6322, name : "A. MacDyver", "assignment" : 2, "points" : 14 },
   { _id: 6234, name : "R. Stiles", "assignment" : 1, "points" : 10 }
] )
```

The following operation uses a write concern document inside of the 
`db.collection.findOneAndDelete()` method with options:

- ``w:1`` to requests acknowledgment that the write operation has 
  propagated to the standalone mongod or the primary in a replica set. 
- ``j:true`` to tell the number of MongoDB instances specified in ``w:1``
  to have the delete written to on-disk journel.
- ``wtimeout : 1000`` to specify a time limit, in milliseconds, 
  for the write concern. ``wtimeout`` is only applicable for ``w`` 
  values greater than 1.

```javascript
db.scores.findOneAndDelete(
   { name: "A. MacDyver" },
   { 
      writeConcern: {  
         w : 1,
         j : true,
         wtimeout : 1000
      } 
   }
)
```

The operation returns the following document:

```javascript
{ _id: 6305, name: 'A. MacDyver', assignment: 5, points: 24 }
```

The document is deleted with the writeConcern options specified.

.. _findOneAndDelete-example-sort-and-replace-document:

### Sort And Delete A Document

The ``scores`` collection contains documents similar to the following:

```javascript
db.scores.insertMany( [
   { _id: 6305, name : "A. MacDyver", "assignment" : 5, "points" : 24 },
   { _id: 6308, name : "B. Batlock", "assignment" : 3, "points" : 22 },
   { _id: 6312, name : "M. Tagnum", "assignment" : 5, "points" : 30 },
   { _id: 6319, name : "R. Stiles", "assignment" : 2, "points" : 12 },
   { _id: 6322, name : "A. MacDyver", "assignment" : 2, "points" : 14 },
   { _id: 6234, name : "R. Stiles", "assignment" : 1, "points" : 10 }
] )
```

The following operation first finds all documents where 
``name : "A. MacDyver"``. It then sorts by ``points`` ascending before 
deleting the document with the lowest points value:

```javascript
db.scores.findOneAndDelete(
   { "name" : "A. MacDyver" },
   { sort : { "points" : 1 } }
)
```

The operation returns the *original* document that has been deleted:

```javascript
{ _id: 6322, name: "A. MacDyver", "assignment" : 2, "points" : 14 }
```

.. _findOneAndDelete-example-project-deleted-document:

### Projecting the Deleted Document

The following operation uses projection to only return the ``_id`` and 
``assignment`` fields in the returned document:

```javascript
db.scores.findOneAndDelete(
   { "name" : "A. MacDyver" },
   { sort : { "points" : 1 }, projection: { "assignment" : 1 } }
)
```

The operation returns the *original* document with the 
``assignment`` and ``_id`` fields: 

```javascript
{ _id: 6322, "assignment" : 2 }
```

.. _findOneAndDelete-example-replace-with-time-limit:

### Update Document with Time Limit

The following operation sets a 5ms time limit to complete the deletion:

```javascript
try {
   db.scores.findOneAndDelete(
      { "name" : "A. MacDyver" },
      { sort : { "points" : 1 }, maxTimeMS : 5 }
   )
}
catch(e){
   print(e)
}
```

If the operation exceeds the time limit, it returns:

```javascript
MongoServerError: operation exceeded time limit: { "ok": 0, "code" : 50, "codeName" : "MaxTimeMSExpired" }
```

> **Note:** 

   This error message has been shortened for brevity.

### Specify Collation

A collection ``myColl`` has the following documents:

```javascript
db.myColl.insertMany( [
   { _id: 1, category: "café", status: "A" },
   { _id: 2, category: "cafe", status: "a" },
   { _id: 3, category: "cafE", status: "a" }
] )
```

The following operation includes the `collation`
option:

```javascript
db.myColl.findOneAndDelete(
   { category: "cafe", status: "a" },
   { collation: { locale: "fr", strength: 1 } }
);
```

The operation returns the following document:

```javascript
{ "_id" : 1, "category" : "café", "status" : "A" }
```
