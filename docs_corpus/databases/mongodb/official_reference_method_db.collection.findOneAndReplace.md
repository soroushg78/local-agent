==================================================

# db.collection.findOneAndReplace() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/compound-operations/#find-and-replace
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#findOneAndReplace(org.bson.conversions.Bson,TDocument)
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.MongoCollectionBase-1.FindOneAndReplace.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_replace_one.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#a3ffba5e95130cc31d5a9ddf57d57b9e6
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/4.8.0/api/pymongo/collection.html#pymongo.collection.Collection.find_one_and_replace
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/compound-operations/#built-in-methods
      :id: nodejs

   .. wayfinding-option:: https://pkg.go.dev/go.mongodb.org/mongo-driver/v2/mongo#Collection.FindOneAndReplace
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-findOneAndReplace/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#findOneAndReplace(clientSession:org.mongodb.scala.ClientSession,filter:org.mongodb.scala.bson.conversions.Bson,replacement:TResult,options:org.mongodb.scala.model.FindOneAndReplaceOptions):org.mongodb.scala.SingleObservable[TResult]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/compound-operations/#find-and-replace
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-collection/find-one-and-replace.html?query=fun%20findOneAndReplace(clientSession:%20ClientSession,%20filter:%20Bson,%20replacement:%20T,%20options:%20FindOneAndReplaceOptions%20=%20FindOneAndReplaceOptions()):%20T?
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Contextual/Mongo.html#find_one_and_replace-instance_method
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/compound-operations/#find-and-replace-a-document
      :id: rust

## Definition

.. method:: db.collection.findOneAndReplace( filter, replacement, options )

   .. |dbcommand| replace:: `update` command

   Replaces a single document based on the specified :ref:`filter
   <findOneAndReplace-filter>`.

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

## Syntax

The `~db.collection.findOneAndReplace()` method has the following 
form:

```javascript
db.collection.findOneAndReplace(
   <filter>,
   <replacement>,
   {
     writeConcern: <document>,
     projection: <document>,
     sort: <document>,
     maxTimeMS: <number>,
     upsert: <boolean>,
     returnDocument: <string>,
     returnNewDocument: <boolean>,
     collation: <document>
   }
)
```

### Fields and Options

The `~db.collection.findOneAndReplace()` method takes the following
fields and options:

   * - `collation`
     - document
     - .. _findOneAndReplace-collation:
     
       Optional. 

       .. include:: /includes/extracts/collation-option.rst

### Returns

Returns the original document by default. Returns the updated document
if `returnDocument` is set to
``after`` or :ref:`returnNewDocument
<findOneAndReplace-returnNewDocument>` is set to ``true``.

## Behavior

### Document Match

`db.collection.findOneAndReplace()` replaces the first matching 
document in the collection that matches the ``filter``. 
The ``sort`` field can be used to influence which document is modified.

### Projection

The ``projection`` field takes a document in the following form:

```javascript
{ field1: <value>, field2: <value> ... }
```

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

For more information on projection, see also:

- `read-operations-projection`

### Sharded Collections

.. _findOneAndReplace-shard-key-modification:

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

To modify the **existing** shard key value with
`db.collection.findOneAndReplace()`:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>`.
  
- You :red:`must` include an equality filter on the full shard key.

.. _findOneAndReplace-missing-shard-key:

### Missing Shard Key

Documents in a sharded collection can be
`missing the shard key fields`. To use
`db.collection.findOneAndReplace()` to set the document's
**missing** shard key, 

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>` if the new shard key value is not
  ``null``.

- You :red:`must` include an equality filter on the full shard key.

> **Note:** 

   .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

See also:

- `shard-key-missing`

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: `db.collection.findOneAndReplace()`

### Oplog Entries

If a ``db.collection.findOneAndReplace()`` operation successfully
replaces a document, the operation adds an entry on the :term:`oplog`
(operations log). If the operation fails or does not find a document to
replace, the operation does not add an entry on the oplog. 

.. _findOneAndReplace-examples:

## Examples

.. _findOneAndReplace-example-replace-document:

### Replace A Document

Create a sample ``scores`` collection with the following documents:

```javascript
db.scores.insertMany([
   { "_id" : 1, "team" : "Fearful Mallards", "score" : 25000 },
   { "_id" : 2, "team" : "Tactful Mooses", "score" : 23500 },
   { "_id" : 3, "team" : "Aquatic Ponies", "score" : 19250 },
   { "_id" : 4, "team" : "Cuddly Zebras", "score" : 15235 },
   { "_id" : 5, "team" : "Garrulous Bears", "score" : 18000 }
]);
```

The following operation finds a document with ``score`` less than
``20000`` and replaces it:

```javascript
db.scores.findOneAndReplace( 
   { "score" : { $lt : 20000 } },  
   { "team" : "Observant Badgers", "score" : 20000 }
)
```

The operation returns the *original* document that has been replaced:

```javascript
{ "_id" : 3, "team" : "Aquatic Ponies", "score" : 19250 }
```

If `returnNewDocument` was
true, the operation would return the replacement document instead.

Although multiple documents meet the filter criteria,
`db.collection.findOneAndReplace` replaces only one document.

.. _findOneAndReplace-example-sort-and-replace-document: 

### Sort and Replace A Document

Create a sample ``scores`` collection with the following documents:

```javascript
db.scores.insertMany([
   { "_id" : 1, "team" : "Fearful Mallards", "score" : 25000 },
   { "_id" : 2, "team" : "Tactful Mooses", "score" : 23500 },
   { "_id" : 3, "team" : "Aquatic Ponies", "score" : 19250 },
   { "_id" : 4, "team" : "Cuddly Zebras", "score" : 15235 },
   { "_id" : 5, "team" : "Garrulous Bears", "score" : 18000 }
]);
```

By including an ascending `sort` on
the ``score`` field, the following example replaces the document with the
lowest score among those documents that match the :ref:`filter
<findOneAndReplace-filter>`:

```javascript
db.scores.findOneAndReplace(
   { "score" : { $lt : 20000 } },
   { "team" : "Observant Badgers", "score" : 20000 },
   { sort: { "score" : 1 } }
)
```

The operation returns the *original* document that has been replaced:

```javascript
{ "_id" : 4, "team" : "Cuddly Zebras", "score" : 15235 }
```

See `findOneAndReplace-example-replace-document` for the non-sorted 
result of this command.

.. _findOneAndReplace-example-project-returned-document:

### Project Specific Fields in Return Document

Create a sample ``scores`` collection with the following documents:

```javascript
db.scores.insertMany([
   { "_id" : 1, "team" : "Fearful Mallards", "score" : 25000 },
   { "_id" : 2, "team" : "Tactful Mooses", "score" : 23500 },
   { "_id" : 3, "team" : "Aquatic Ponies", "score" : 19250 },
   { "_id" : 4, "team" : "Cuddly Zebras", "score" : 15235 },
   { "_id" : 5, "team" : "Garrulous Bears", "score" : 18000 }
])
```

The following operation uses :ref:`projection
<findOneAndReplace-projection>` to only display the ``team`` field in
the returned document:

```javascript
db.scores.findOneAndReplace(
   { "score" : { $lt : 22250 } },
   { "team" : "Therapeutic Hamsters", "score" : 22250 },
   { sort : { "score" : 1 }, projection: { "_id" : 0, "team" : 1 } }
)
```

The operation returns the *original* document with only the ``team`` field: 

```javascript
{ "team" : "Cuddly Zebras" }
```

.. _findOneAndReplace-example-replace-with-time-limit:

### Replace Document with Time Limit

The following operation sets a 5ms time limit to complete:

```javascript
try {
   db.scores.findOneAndReplace(
      { "score" : { $gt : 25000 } },
      { "team" : "Emphatic Rhinos", "score" : 25010 },
      { maxTimeMS: 5 } 
   );
} catch(e){
   print(e);
}
```

If the operation exceeds the time limit, it returns:

```javascript
Error: findAndModifyFailed failed: { "ok" : 0, "errmsg" : "operation exceeded time limit", "code" : 50 }
```

.. _findOneAndReplace-example-replace-with-upsert:

### Replace Document with Upsert

The following operation uses the :ref:`upsert
<findOneAndReplace-upsert>` field to insert the replacement document if
no document matches the `filter`:

```javascript
try {
   db.scores.findOneAndReplace( 
      { "team" : "Fortified Lobsters" },
      { "_id" : 6019, "team" : "Fortified Lobsters" , "score" : 32000},
      { upsert : true, returnDocument: "after" }
   );
} catch (e){
   print(e);
}
```

The operation returns the following:

```javascript
{
   "_id" : 6019,
   "team" : "Fortified Lobsters",
   "score" : 32000
}
```

If ``returnDocument: "before"`` was set, the operation would return
``null`` because there is no original document to return.

### Specify Collation

Create a sample ``myColl`` collection with the following documents:

```javascript
db.myColl.insertMany([
   { _id: 1, category: "café", status: "A" },
   { _id: 2, category: "cafe", status: "a" },
   { _id: 3, category: "cafE", status: "a" }
]);
```

The following operation includes the `collation`
option:

```javascript
db.myColl.findOneAndReplace(
   { category: "cafe", status: "a" },
   { category: "cafÉ", status: "Replaced" },
   { collation: { locale: "fr", strength: 1 } }
);
```

The operation returns the following document:

```javascript
{ "_id" : 1, "category" : "café", "status" : "A" }
```
