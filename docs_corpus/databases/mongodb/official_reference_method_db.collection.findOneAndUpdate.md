==================================================

# db.collection.findOneAndUpdate() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/compound-operations/#find-and-update
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#findOneAndUpdate(org.bson.conversions.Bson,org.bson.conversions.Bson)
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.MongoCollectionBase-1.FindOneAndUpdate.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_update_one.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#ab3cae2a4458d1b47fe0155a9409fdef1
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/stable/api/pymongo/collection.html#pymongo.collection.Collection.find_one_and_update
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/6.9/classes/Collection.html#findOneAndUpdate
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/compound-operations/#find-and-update
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-findOneAndUpdate/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#findOneAndUpdate(clientSession:org.mongodb.scala.ClientSession,filter:org.mongodb.scala.bson.conversions.Bson,update:Seq[org.mongodb.scala.bson.conversions.Bson],options:org.mongodb.scala.model.FindOneAndUpdateOptions):org.mongodb.scala.SingleObservable[TResult]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/compound-operations/#find-and-update
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-collection/find-one-and-update.html?query=fun%20findOneAndUpdate(clientSession:%20ClientSession,%20filter:%20Bson,%20update:%20Bson,%20options:%20FindOneAndUpdateOptions%20=%20FindOneAndUpdateOptions()):%20T?
      :id: kotlin-sync

   .. wayfinding-option:: https://www.rubydoc.info/github/mongoid/mongoid/Mongoid/Contextual/Mongo:find_one_and_update
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/compound-operations/#find-and-update-a-document
      :id: rust

## Definition

.. method:: db.collection.findOneAndUpdate( filter, update, options )

   .. |dbcommand| replace:: `findAndModify` command

   Updates a single document based on the ``filter`` and
   ``sort`` criteria.

   .. tip::

      .. versionadded:: 8.0

         The `~db.collection.updateOne` method includes a ``sort`` option
         to update the first document in a user specified sort order.

   :returns:
      Returns the original document by default. Returns the updated document
      if `returnNewDocument` is set to
      ``true`` or `returnDocument` is
      set to ``after``.

## Compatibility

.. |operator-method| replace:: ``db.collection.findOneAndUpdate()``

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

``db.collection.findOneAndUpdate()`` has the following
form:

```javascript
db.collection.findOneAndUpdate(
    <filter>,
    <update document or aggregation pipeline>,
    {
      writeConcern: <document>,
      projection: <document>,
      sort: <document>,
      maxTimeMS: <number>,
      upsert: <boolean>,
      returnDocument: <string>,
      returnNewDocument: <boolean>,
      collation: <document>,
      arrayFilters: [ <filterdocument1>, ... ]
    }
)
```

### Parameters

``db.collection.findOneAndUpdate()`` takes the following
parameters:

## Behavior

### Performance

.. |findMethod| replace:: ``findOneAndUpdate()``

### Document Match

``findOneAndUpdate()`` updates the first matching
document in the collection that matches the ``filter``. If no document
matches the ``filter``, no document is updated.

The ``sort`` parameter can be used to influence which document is updated.

### Projection

The ``projection`` parameter takes a document in the following form:

```javascript
{ field1 : <value>, field2 : <value> ... }
```

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

### Sharded Collections

.. _findOneAndUpdate-shard-key-modification:

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

To modify the **existing** shard key value with
``findOneAndUpdate()``:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>`.
  
- You :red:`must` include an equality filter on the full shard key.

.. _findOneAndUpdate-missing-shard-key:

### Missing Shard Key

Documents in a sharded collection can be
`missing the shard key fields`. To use
``findOneAndUpdate()`` to set the document's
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

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``findOneAndUpdate()``

### Oplog Entries

If a ``findOneAndUpdate()`` operation successfully updates
a document, the operation adds an entry on the :term:`oplog` (operations
log). If the operation fails or does not find a document to update, the
operation does not add an entry on the oplog. 

.. _findOneAndUpdate-examples:

## Examples

.. _findOneAndUpdate-example-replace-document:

### Update A Document

The ``grades`` collection contains documents similar to the following:

```javascript
{ _id: 6305, name : "A. MacDyver", "assignment" : 5, "points" : 24 },
{ _id: 6308, name : "B. Batlock", "assignment" : 3, "points" : 22 },
{ _id: 6312, name : "M. Tagnum", "assignment" : 5, "points" : 30 },
{ _id: 6319, name : "R. Stiles", "assignment" : 2, "points" : 12 },
{ _id: 6322, name : "A. MacDyver", "assignment" : 2, "points" : 14 },
{ _id: 6234, name : "R. Stiles", "assignment" : 1, "points" : 10 }
```

The following operation finds the first document where ``name : R. Stiles``
and increments the score by ``5``:

```javascript
db.grades.findOneAndUpdate(
   { "name" : "R. Stiles" },
   { $inc: { "points" : 5 } }
)
```

The operation returns the *original* document before the update:

```javascript
{ _id: 6319, name: "R. Stiles", "assignment" : 2, "points" : 12 }
```

If ``returnNewDocument`` was true, the operation would return the
updated document instead.

.. _findOneAndUpdate-example-sort-and-replace-document:

### Sort And Update A Document

The ``grades`` collection contains documents similar to the following:

```javascript
{ _id: 6305, name : "A. MacDyver", "assignment" : 5, "points" : 24 },
{ _id: 6308, name : "B. Batlock", "assignment" : 3, "points" : 22 },
{ _id: 6312, name : "M. Tagnum", "assignment" : 5, "points" : 30 },
{ _id: 6319, name : "R. Stiles", "assignment" : 2, "points" : 12 },
{ _id: 6322, name : "A. MacDyver", "assignment" : 2, "points" : 14 },
{ _id: 6234, name : "R. Stiles", "assignment" : 1, "points" : 10 }
```

The following operation updates a document where ``name : "A. MacDyver"``.  The
operation sorts the matching documents by ``points`` ascending to update the
matching document with the least points.

```javascript
db.grades.findOneAndUpdate(
   { "name" : "A. MacDyver" },
   { $inc : { "points" : 5 } },
   { sort : { "points" : 1 } }
)
```

The operation returns the *original* document before the update:

```javascript
{ _id: 6322, name: "A. MacDyver", "assignment" : 2, "points" : 14 }
```

.. _findOneAndUpdate-example-project-returned-document:

### Project the Returned Document

The following operation uses projection to only display the ``_id``,
``points``, and ``assignment`` fields in the returned document:

```javascript
db.grades.findOneAndUpdate(
   { "name" : "A. MacDyver" },
   { $inc : { "points" : 5 } },
   { sort : { "points" : 1 }, projection: { "assignment" : 1, "points" : 1 } }
)
```

The operation returns the *original* document with only the
fields specified in the ``projection`` document and the ``_id`` field as it was not
explicitly suppressed (``_id: 0``) in the `projection document`.

```javascript
{ "_id" : 6322, "assignment" : 2, "points" : 14 }
```

.. _findOneAndUpdate-example-replace-with-time-limit:

### Update Document with Time Limit

The following operation sets a 5ms time limit to complete the update:

```javascript
try {
   db.grades.findOneAndUpdate(
      { "name" : "A. MacDyver" },
      { $inc : { "points" : 5 } },
      { sort: { "points" : 1 }, maxTimeMS : 5 };
   );
}
catch(e){
   print(e);
}
```

If the operation exceeds the time limit, it returns:

```javascript
Error: findAndModifyFailed failed: { "ok" : 0, "errmsg" : "operation exceeded time limit", "code" : 50 }
```

.. _findOneAndUpdate-example-replace-with-upsert:

### Update Document with Upsert

The following operation uses the ``upsert`` field to insert the update
document if nothing matches the ``filter``:

```javascript
try {
db.grades.findOneAndUpdate(
   { "name" : "A.B. Abracus" },
   { $set: { "name" : "A.B. Abracus", "assignment" : 5}, $inc : { "points" : 5 } },
   { sort: { "points" : 1 }, upsert:true, returnNewDocument : true }
);
}
catch (e){
   print(e);
}
```

The operation returns the following:

```javascript
{
   "_id" : ObjectId("5789249f1c49e39a8adc479a"),
   "name" : "A.B. Abracus",
   "assignment" : 5,
   "points" : 5
}
```

If ``returnNewDocument`` was false, the operation would return ``null`` as
there is no original document to return.

### Specify Collation

A collection ``myColl`` has the following documents:

```javascript
{ _id: 1, category: "café", status: "A" }
{ _id: 2, category: "cafe", status: "a" }
{ _id: 3, category: "cafE", status: "a" }
```

The following operation includes the `collation`
option:

```javascript
db.myColl.findOneAndUpdate(
   { category: "cafe" },
   { $set: { status: "Updated" } },
   { collation: { locale: "fr", strength: 1 } }
);
```

The operation returns the following document:

```javascript
{ "_id" : 1, "category" : "café", "status" : "A" }
```

.. _findOneAndUpdate-arrayFilters:

### Array Update Operations with ``arrayFilters``

> **Note:** 

   .. include:: /includes/extracts/arrayFilters-update-aggregation-restriction.rst

### Update Elements Match ``arrayFilters`` Criteria

> **Note:** 

   .. include:: /includes/extracts/arrayFilters-update-aggregation-restriction.rst

Create a collection ``students`` with the following documents:

```javascript
db.students.insertMany( [
   { "_id" : 1, "grades" : [ 95, 92, 90 ] },
   { "_id" : 2, "grades" : [ 98, 100, 102 ] },
   { "_id" : 3, "grades" : [ 95, 110, 100 ] }
] )
```

To modify all elements that are greater than or equal to ``100`` in the
``grades`` array, use the filtered positional operator
:update:`$[\<identifier\>]` with the ``arrayFilters`` option in the
`db.collection.findOneAndUpdate` method:

```javascript
db.students.findOneAndUpdate(
   { grades: { $gte: 100 } },
   { $set: { "grades.$[element]" : 100 } },
   { arrayFilters: [ { "element": { $gte: 100 } } ] }
)
```

The operation updates the ``grades`` field for a single document, and
after the operation, the collection has the following documents:

```javascript
{ "_id" : 1, "grades" : [ 95, 92, 90 ] }
{ "_id" : 2, "grades" : [ 98, 100, 100 ] }
{ "_id" : 3, "grades" : [ 95, 110, 100 ] }
```

### Update Specific Elements of an Array of Documents

> **Note:** 

   .. include:: /includes/extracts/arrayFilters-update-aggregation-restriction.rst

Create a collection ``students2`` with the following documents:

```javascript
db.students2.insertMany( [
   {
      "_id" : 1,
      "grades" : [
         { "grade" : 80, "mean" : 75, "std" : 6 },
         { "grade" : 85, "mean" : 90, "std" : 4 },
         { "grade" : 85, "mean" : 85, "std" : 6 }
      ]
   },
   {
      "_id" : 2,
      "grades" : [
         { "grade" : 90, "mean" : 75, "std" : 6 },
         { "grade" : 87, "mean" : 90, "std" : 3 },
         { "grade" : 85, "mean" : 85, "std" : 4 }
      ]
   }
] )
```

The following operation finds a document where the ``_id`` field equals
``1`` and uses the filtered positional operator :update:`$[\<identifier\>]` with
the ``arrayFilters`` to modify the ``mean`` for all elements in the
``grades`` array where the grade is greater than or equal to ``85``.

```javascript
db.students2.findOneAndUpdate(
   { _id : 1 },
   { $set: { "grades.$[elem].mean" : 100 } },
   { arrayFilters: [ { "elem.grade": { $gte: 85 } } ] }
)
```

The operation updates the ``grades`` field for a single document, and after the
operation, the collection has the following documents:

```javascript
{
   "_id" : 1,
   "grades" : [
      { "grade" : 80, "mean" : 75, "std" : 6 },
      { "grade" : 85, "mean" : 100, "std" : 4 },
      { "grade" : 85, "mean" : 100, "std" : 6 }
    ]
}
{
   "_id" : 2,
   "grades" : [
      { "grade" : 90, "mean" : 75, "std" : 6 },
      { "grade" : 87, "mean" : 90, "std" : 3 },
      { "grade" : 85, "mean" : 85, "std" : 4 }
   ]
}
```

.. _findOneAndUpdate-agg-pipeline:

### Use an Aggregation Pipeline for Updates

`db.collection.findOneAndUpdate()` can accept an aggregation pipeline 
for the update. The pipeline can consist of the following stages:

- `$addFields` and its alias `$set`

- `$project` and its alias `$unset`

- `$replaceRoot` and its alias `$replaceWith`

Using the aggregation pipeline allows for a more expressive update
statement, such as expressing conditional updates based on current
field values or updating one field using the value of another field(s).

For example, create a collection ``students2`` with the following
documents:

```javascript
db.students2.insertMany( [
   {
      "_id" : 1,
      "grades" : [
         { "grade" : 80, "mean" : 75, "std" : 6 },
         { "grade" : 85, "mean" : 90, "std" : 4 },
         { "grade" : 85, "mean" : 85, "std" : 6 }
      ]
   },
   {
      "_id" : 2,
      "grades" : [
         { "grade" : 90, "mean" : 75, "std" : 6 },
         { "grade" : 87, "mean" : 90, "std" : 3 },
         { "grade" : 85, "mean" : 85, "std" : 4 }
      ]
   }
] )
```

The following operation finds a document where the ``_id`` field equals
``1`` and uses an aggregation pipeline to calculate a new field
``total`` from the ``grades`` field:

```javascript
db.students2.findOneAndUpdate(
   { _id : 1 },
   [ { $set: { "total" : { $sum: "$grades.grade" } } } ],  // The $set stage is an alias for ``$addFields`` stage
   { returnNewDocument: true }
)
```

> **Note:** 

   The ``$set`` used in the pipeline refers to the aggregation stage
   `$set` and not the update operator `$set`.

The operation returns the *updated* document :

```javascript
{ 
  "_id" : 1, 
  "grades" : [ { "grade" : 80, "mean" : 75, "std" : 6 }, { "grade" : 85, "mean" : 90, "std" : 4 }, { "grade" : 85, "mean" :85, "std" : 6 } ], 
  "total" : 250
}
```
