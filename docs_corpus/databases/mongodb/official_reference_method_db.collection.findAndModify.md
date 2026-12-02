==============================================

# db.collection.findAndModify() (mongosh method)

.. EDITS to db.collection.findAndModify.txt must be carried over
   (possibly w modifications) to the command findAndModify.txt and vice
   versa

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/compound-operations/#find-and-update
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#findOneAndUpdate(org.bson.conversions.Bson,org.bson.conversions.Bson)
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.IMongoCollection-1.FindOneAndUpdate.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_find_and_modify.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#ad8a81d6d2b34cf3ece9e21d28f0e1d58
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

   .. wayfinding-option:: https://www.rubydoc.info/github/mongodb/mongoid/Mongoid/Contextual/Mongo#find_one_and_update-instance_method 
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/compound-operations/#find-and-update-a-document
      :id: rust

> **Note:** Deprecated ``mongosh`` Method

   Use `~db.collection.findOneAndUpdate()`,
   `~db.collection.findOneAndDelete()`, or
   `~db.collection.findOneAndReplace()`   instead.

## Definition

.. method:: db.collection.findAndModify(document)

   .. |dbcommand| replace:: `findAndModify` command

   Updates and returns a single document. By default, the returned
   document does not include the modifications made on the update. To
   return the document with the modifications made on the update, use
   the ``new`` option.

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

## Syntax

.. versionchanged:: 5.0

``db.collection.findAndModify()`` has the following
form:

```javascript
db.collection.findAndModify({
    query: <document>,
    sort: <document>,
    remove: <boolean>,
    update: <document or aggregation pipeline>,
    new: <boolean>,
    fields: <document>,
    upsert: <boolean>,
    bypassDocumentValidation: <boolean>,
    writeConcern: <document>,
    maxTimeMS: <integer>,
    collation: <document>,
    arrayFilters: [ <filterdocument1>, ... ],
    let: <document> // Added in MongoDB 5.0
});
```

### Parameters

``db.collection.findAndModify()`` takes a document
parameter with the following embedded document fields:

.. |operation| replace:: ``findAndModify()``

## Return Data

For remove operations, if the query matches a document,
``findAndModify()`` returns the removed document.
If the query does not match a document to remove,
``findAndModify()`` returns ``null``.

For update operations, ``findAndModify()`` returns
one of the following:

## Behavior

### Performance

.. |findMethod| replace:: ``findAndModify()``

.. _fields-projection:

### ``fields`` Projection

The ``fields`` option takes a document in the following form:

```javascript
{ field1: <value>, field2: <value> ... }
```

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

.. _upsert-and-unique-index:

### Upsert with Unique Index

.. _method-findAndModify-sharded-collection:

### Sharded Collections

To use `findAndModify` on a sharded collection:

- If you only target one shard, you can use a partial shard key in the ``query`` field or,

- You can provide an equality condition on a full shard key in the ``query`` field. 

- Starting in version 7.1, you do not need to provide the :term:`shard key` 
  or ``_id`` field in the query specification. 

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

To update the **existing** shard key value with
``findAndModify()``:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>`.
  
- You :red:`must` include an equality filter on the full shard key.

.. _method-findAndModify-missing-shard-key:

### Missing Shard Key

Documents in a sharded collection can be
`missing the shard key fields`. To use
`db.collection.findAndModify()` to set the document's
**missing** shard key: 

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>` if the new shard key value is not
  ``null``.

- You :red:`must` include an equality filter on the full shard key.

> **Note:** 

   .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

### Schema Validation

.. _findAndModify-method-and-update:

### Comparisons with the ``update`` Method

.. COMMENT |operation| is replaced above
.. |return-object| replace:: the pre-modified version of the document

When updating a document, |operation| and the
`~db.collection.updateOne()` method operate differently:

- If multiple documents match the update criteria, for
  |operation|, you can specify a ``sort`` to provide some
  measure of control on which document to update.

  `~db.collection.updateOne()` updates the first document that
  matches.

- By default, |operation| returns |return-object|. To
  obtain the updated document, use the ``new`` option.

  The `~db.collection.updateOne()` method returns a
  `WriteResult` object that contains the status of the operation.
  
  To return the updated document, use the `~db.collection.find()`
  method. However, other updates may have modified the document between
  your update and the document retrieval. Also, if the update modified
  only a single document but multiple documents matched, you will need to
  use additional logic to identify the updated document.

When modifying a *single* document, both |operation| and the
`~db.collection.updateOne()` method *atomically* update the
document. See `/core/write-operations-atomicity` for more
details about interactions and order of operations of these methods.

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

### Oplog Entries

If a ``findAndModify()`` operation successfully finds and
modifies a document, the operation adds an entry on the :term:`oplog`
(operations log). If the operation fails or does not find a document to
modify, the operation does not add an entry on the oplog. 

### Write Concern Errors

In MongoDB versions earlier than 6.0, if the ``findAndModify`` command
is run on a sharded cluster, `mongos` discards the
:data:`writeConcernError` document if the shard response contains
an error. In MongoDB 6.0 and later, `mongos` returns
``writeConcernError``.

## Examples

### Update and Return

The following method updates and returns an existing document in the
people collection where the document matches the query criteria:

```javascript
db.people.findAndModify({
    query: { name: "Tom", state: "active", rating: { $gt: 10 } },
    sort: { rating: 1 },
    update: { $inc: { score: 1 } }
})
```

This method performs the following actions:

#. The ``query`` finds a document in the ``people`` collection
   where the ``name`` field has the value ``Tom``, the ``state``
   field has the value ``active`` and the ``rating`` field has a
   value `greater than` 10.

#. The ``sort`` orders the results of the query in ascending order.
   If multiple documents meet the ``query`` condition, the method
   will select for modification the first document as ordered by
   this ``sort``.

#. The update `increments` the value of the
   ``score`` field by 1.

#. The method returns the original (i.e. pre-modification) document
   selected for this update:

   .. code-block:: javascript

      {
        "_id" : ObjectId("50f1e2c99beb36a0f45c6453"),
        "name" : "Tom",
        "state" : "active",
        "rating" : 100,
        "score" : 5
      }

   To return the updated document, add the ``new:true`` option to
   the method.

   If no document matched the ``query`` condition, the method
   returns ``null``.

.. _findAndModify-upsert-example:

### Upsert

The following method includes the ``upsert: true`` option for the
``update`` operation to either update a matching document or, if no
matching document exists, create a new document:

```javascript
db.people.findAndModify({
    query: { name: "Gus", state: "active", rating: 100 },
    sort: { rating: 1 },
    update: { $inc: { score: 1 } },
    upsert: true
})
```

If the method finds a matching document, the method performs an update.

If the method does **not** find a matching document, the method creates
a new document. Because the method included the ``sort`` option, it
returns an empty document ``{ }`` as the original (pre-modification)
document:

```javascript
{ }
```

If the method did **not** include a ``sort`` option, the method returns
``null``.

```javascript
null
```

### Return New Document

The following method includes both the ``upsert: true`` option and the
``new:true`` option. The method either updates a matching document and
returns the updated document or, if no matching document exists,
inserts a document and returns the newly inserted document in the
``value`` field.

In the following example, no document in the ``people`` collection
matches the ``query`` condition:

```javascript
db.people.findAndModify({
    query: { name: "Pascal", state: "active", rating: 25 },
    sort: { rating: 1 },
    update: { $inc: { score: 1 } },
    upsert: true,
    new: true
})
```

The method returns the newly inserted document:

```javascript
{
   "_id" : ObjectId("50f49ad6444c11ac2448a5d6"),
   "name" : "Pascal",
   "rating" : 25,
   "score" : 1,
   "state" : "active"
}
```

.. _findAndModify-wrapper-sorted-remove:

### Sort and Remove

By including a ``sort`` specification on the ``rating`` field, the
following example removes from the ``people`` collection a single
document with the ``state`` value of ``active`` and the lowest
``rating`` among the matching documents:

```javascript
db.people.findAndModify(
   {
     query: { state: "active" },
     sort: { rating: 1 },
     remove: true
   }
)
```

The method returns the deleted document:

```javascript
{
   "_id" : ObjectId("52fba867ab5fdca1299674ad"),
   "name" : "XYZ123",
   "score" : 1,
   "state" : "active",
   "rating" : 3
}
```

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
db.myColl.findAndModify({
    query: { category: "cafe", status: "a" },
    sort: { category: 1 },
    update: { $set: { status: "Updated" } },
    collation: { locale: "fr", strength: 1 }
});
```

The operation returns the following document:

```javascript
{ "_id" : 1, "category" : "café", "status" : "A" }
```

.. _findAndModify-arrayFilters:

### Specify ``arrayFilters`` for an Array Update Operations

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

To update all elements that are greater than or equal to ``100`` in the
``grades`` array, use the filtered positional operator
:update:`$[\<identifier\>]` with the ``arrayFilters`` option in the
`db.collection.findAndModify` method:
   

```javascript
db.students.findAndModify({
   query: { grades: { $gte: 100 } },
   update: { $set: { "grades.$[element]" : 100 } },
   arrayFilters: [ { "element": { $gte: 100 } } ]
})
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
the ``arrayFilters`` to update the ``mean`` for all elements in the
``grades`` array where the grade is greater than or equal to ``85``.

```javascript
db.students2.findAndModify({
   query: { _id : 1 },
   update: { $set: { "grades.$[elem].mean" : 100 } },
   arrayFilters: [ { "elem.grade": { $gte: 85 } } ] 
})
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

.. _findAndModify-agg-pipeline:

### Use an Aggregation Pipeline for Updates

`db.collection.findAndModify()` can accept an aggregation pipeline for 
the update. The pipeline can consist of the following stages:

- `$addFields` and its alias `$set`

- `$project` and its alias `$unset`

- `$replaceRoot` and its alias `$replaceWith`

Using the aggregation pipeline allows for a more expressive update
statement, such as expressing conditional updates based on current
field values or updating one field using the value of another field(s).

For example, create a collection ``students2`` with the following documents:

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
db.students2.findAndModify( {
   query: {  "_id" : 1 },
   update: [ { $set: { "total" : { $sum: "$grades.grade" } } } ],  // The $set stage is an alias for ``$addFields`` stage
   new: true
} )
```

> **Note:** 

   The ``$set`` used in the pipeline refers to the aggregation stage
   `$set` and not the update operator `$set`.

The operation returns the *updated* document:

```javascript
{
   "_id" : 1,
   "grades" : [ { "grade" : 80, "mean" : 75, "std" : 6 }, { "grade" : 85, "mean" : 90, "std" : 4 }, { "grade" : 85, "mean" : 85, "std" : 6 } ],
   "total" : 250
}
```

.. _db.collection.findAndModify-let-example:

### Use Variables in ``let``

.. |let-option| replace:: `let`

.. versionadded:: 5.0

To define variables that you can access elsewhere in the command, use
the |let-option| option.

> **Note:** 

   To filter results using a variable, you must access the variable
   within the `$expr` operator.

Create a collection ``cakeFlavors``:

```javascript
db.cakeFlavors.insertMany( [
   { _id: 1, flavor: "chocolate" },
   { _id: 2, flavor: "strawberry" },
   { _id: 3, flavor: "cherry" }
] )
```

The following example defines a ``targetFlavor`` variable in ``let`` and
uses the variable to change the cake flavor from cherry to orange:

```javascript
db.cakeFlavors.findAndModify( {
   query: {
      $expr: { $eq: [ "$flavor", "$$targetFlavor" ] }
   },
   update: { flavor: "orange" },
   let: { targetFlavor: "cherry" }
} )
```

.. _findAndModify-example-user-roles-system-variable:

### User Roles and Document Updates

Starting in MongoDB 7.0, you can use the new :variable:`USER_ROLES`
system variable to return user `roles`.

The example in this section shows updates to fields in a collection
containing medical information. The example reads the current user roles
from the ``USER_ROLES`` system variable and only performs the updates if
the user has a specific role.

To use a system variable, add ``$$`` to the start of the variable name.
Specify the ``USER_ROLES`` system variable as ``$$USER_ROLES``.

The example creates these users:

- ``James`` with a ``Billing`` role.
- ``Michelle`` with a ``Provider`` role.

Perform the following steps to create the roles, users, and collection:

.. procedure::
   :style: normal

   .. step:: Create the roles

      Create roles named ``Billing`` and ``Provider`` with the required
      privileges and resources.

      Run:

      .. code-block:: javascript

         db.createRole( { role: "Billing", privileges: [ { resource: { db: "test",
            collection: "medicalView" }, actions: [ "find" ] } ], roles: [ ] } )
         db.createRole( { role: "Provider", privileges: [ { resource: { db: "test",
            collection: "medicalView" }, actions: [ "find" ] } ], roles: [ ] } )

   .. step:: Create the users

      Create users named ``James`` and ``Michelle`` with the required
      roles.

      .. code-block:: javascript

         db.createUser( {
            user: "James",
            pwd: "js008",
            roles: [
               { role: "Billing", db: "test" }
            ]
         } )

         db.createUser( {
            user: "Michelle",
            pwd: "me009",
            roles: [
               { role: "Provider", db: "test" }
            ]
         } )

   .. step:: Create the collection

      Run:

      .. code-block:: javascript

         db.medical.insertMany( [
            {
               _id: 0,
               patientName: "Jack Jones",
               diagnosisCode: "CAS 17",
               creditCard: "1234-5678-9012-3456"
            },
            {
               _id: 1,
               patientName: "Mary Smith",
               diagnosisCode: "ACH 01",
               creditCard: "6541-7534-9637-3456"
            }
         ] )

Log in as as ``Michelle``, who has the ``Provider`` role, and perform an
update:

.. procedure::
   :style: normal

   .. step:: Log in as ``Michelle``

      .. include:: /includes/user-roles-system-variable-example-login-michelle.rst

   .. step:: Perform update
   
      .. include:: /includes/user-roles-system-variable-find-and-modify-example.rst

The previous example uses `$setIntersection` to return
documents where the intersection between the ``"Provider"`` string and
the user roles from ``$$USER_ROLES.role`` is not empty. ``Michelle`` has
the ``Provider`` role, so the update is performed.

Next, log in as as ``James``, who does not have the ``Provider`` role,
and attempt to perform the same update:

.. procedure::
   :style: normal

   .. step:: Log in as ``James``

      .. include:: /includes/user-roles-system-variable-example-login-james.rst

   .. step:: Attempt to perform update
   
      .. include:: /includes/user-roles-system-variable-find-and-modify-example.rst

The previous example does not update any documents.
