==========================================

# db.collection.updateOne() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/write-operations/modify/#update
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/write-update-documents/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/write-operations/modify/#update-one-document
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_update_one.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/write/update/#update-one-document
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/update/#update-one-document
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/write-operations/modify/#update-documents
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/modify/#update
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/write/update/#update-one-document
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/write-ops/#update-a-single-document
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/modify/#update
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/update/#update-one-document
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Persistable/Updatable.html#update_attribute-instance_method 
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/change/#update-documents
      :id: rust

## Definition

.. method:: db.collection.updateOne(filter, update, options)

   .. |dbcommand| replace:: `update` command

   Updates a single document within the collection based on the filter.

## Compatibility

.. |operator-method| replace:: ``db.collection.updateOne()``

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

The ``updateOne()`` method has the following syntax:

```javascript
db.collection.updateOne(
   <filter>,
   <update>,
   {
     upsert: <boolean>,
     writeConcern: <document>,
     collation: <document>,
     arrayFilters: [ <filterdocument1>, ... ],
     hint:  <document|string>,
     let: <document>,
     sort: <document>,
     maxTimeMS: <int>,
     bypassDocumentValidation: <boolean>
   }
)
```

### Parameters

The ``db.collection.updateOne()`` method takes the following
parameters:

### Returns

The method returns a document that contains:

- ``matchedCount`` containing the number of matched documents

- ``modifiedCount`` containing the number of modified documents

- ``upsertedId`` containing the ``_id`` for the upserted document

- ``upsertedCount`` containing the number of upserted documents

- A boolean ``acknowledged`` as ``true`` if the operation ran with
  :term:`write concern` or ``false`` if write concern was disabled

## Access Control

On deployments running with :setting:`~security.authorization`, the
user must have access that includes the following privileges:

- :authaction:`update` action on the specified collection(s).

- :authaction:`find` action on the specified collection(s).

- :authaction:`insert` action on the specified collection(s) if the
  operation results in an upsert.

The built-in role :authrole:`readWrite` provides the required
privileges.

.. _updateOne-behavior:

## Behavior

### Updates a Single Document

``db.collection.updateOne()`` finds the first document that
matches the `filter` and applies the specified
`update` modifications.

.. _updateOne-behavior-update-expressions:

### Update with an Update Operator Expressions Document

For the `update specifications`, the
``db.collection.updateOne()`` method can accept a document that
only contains `update operator` expressions.

For example:

```javascript
db.collection.updateOne( 
   <query>,
   { $set: { status: "D" }, $inc: { quantity: 2 } },
   ...
)
```

.. _updateOne-behavior-aggregation-pipeline:

### Update with an Aggregation Pipeline

The ``db.collection.updateOne()`` method can accept an 
`aggregation pipeline` 
``[ <stage1>, <stage2>, ... ]`` that specifies the modifications to perform. 
The pipeline can consist of the following stages:

- `$addFields` and its alias `$set`

- `$project` and its alias `$unset`

- `$replaceRoot` and its alias `$replaceWith`

Using the aggregation pipeline allows for a more expressive update
statement, such as expressing conditional updates based on current
field values or updating one field using the value of another field(s).

For example:

```javascript
db.collection.updateOne( 
   <query>,
   [ 
      { $set: { status: "Modified", comments: [ "$misc1", "$misc2" ] } }, 
      { $unset: [ "misc1", "misc2" ] } 
   ]
   ...
)
```

> **Note:** 

   .. include:: /includes/set-aggregation-versus-update.rst

For examples, see `updateOne-example-agg`.

### Upsert

- .. include:: /includes/fact-7-1-sharded-upsert.rst

- If ``upsert: true`` and no documents match the ``filter``, 
  ``db.collection.updateOne()`` creates a new 
  document based on the ``filter`` criteria and ``update`` 
  modifications. See `updateOne-example-update-with-upsert`.
  
- For additional ``db.collection.updateOne()`` behavior on a 
  sharded collection, see `updateOne-sharded-collection`.

.. _updateOne-capped-collection:

### Capped Collection

.. _updateOne-sharded-collection:

### Sharded Collections

.. _updateOne-sharded-upsert:

### ``upsert`` on a Sharded Collection

To use ``db.collection.updateOne()`` on a sharded collection:

- .. include:: /includes/fact-7-1-sharded-upsert.rst

- If you don't specify ``upsert: true``, you must include an exact
  match on the ``_id`` field or target a single shard (such as by
  including the shard key in the `filter`).

.. _updateOne-shard-key-modification:

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

To modify the **existing** shard key value with
``db.collection.updateOne()``:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>`. 

- You :red:`must` include an equality :ref:`filter
  <update-one-filter>` on the full shard key.

See also `updateOne-sharded-upsert`.

.. _updateOne-missing-shard-key:

### Missing Shard Key

- Starting in version 7.1, you do not need to provide the :term:`shard key` 
  or ``_id`` field in the query specification. 

- Documents in a sharded collection can be
  `missing the shard key fields`. To use
  ``db.collection.updateOne()`` to set a **missing** shard key, 
  you :red:`must` run on a `~bin.mongos`. Do :red:`not` issue 
  the operation directly on the shard.

  In addition, the following requirements also apply:

  .. list-table::
     :header-rows: 1
     :widths: 30 70

     * - Task

       - Requirements

     * - To set to ``null``

       - Requires equality filter on the full shard key if
         ``upsert: true``.

     * - To set to a non-``null`` value

       - :red:`Must` be performed either inside a
         `transaction` or as a
         `retryable write`.

         Requires equality filter on the full shard key if ``upsert: true``.

  .. tip::

     .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

See also:

- `updateOne-sharded-upsert`

- `shard-key-missing`

### Explainability

``updateOne()`` is not compatible with
`db.collection.explain()`.

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``db.collection.updateOne()``

### Oplog Entries

If a ``db.collection.updateOne()`` operation successfully updates a
document, the operation adds an entry on the :term:`oplog` (operations
log). If the operation fails or does not find a document to update, the
operation does not add an entry on the oplog. 

.. _updateOne-method-examples:

## Examples

.. _updateOne-example-update:

### Update using Update Operator Expressions

The ``restaurant`` collection contains the following documents:

```javascript
db.restaurant.insertMany( [
   { _id: 1, name: "Central Perk Cafe", Borough: "Manhattan" },
   { _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
   { _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 0 }
] )
```

The following operation sets the ``violations`` field on the document
where ``name`` is ``Central Perk Cafe``:

```javascript
try {
   db.restaurant.updateOne( 
      { "name" : "Central Perk Cafe" }, 
      { $set: { "violations" : 3 } } 
   );
} catch (e) {
   print(e);
}
```

The operation returns:

```javascript
{ "acknowledged" : true, "matchedCount" : 1, "modifiedCount" : 1 }
```

If no matches were found, the operation instead returns:

```javascript
{ "acknowledged" : true, "matchedCount" : 0, "modifiedCount" : 0 }
```

Setting ``upsert: true`` would insert the document if no match was found. See 
`updateOne-example-update-with-upsert`

.. _updateOne-example-agg:

### Update with Aggregation Pipeline

``db.collection.updateOne()`` can use an aggregation pipeline to express
a more complex update, such as a conditional update based on current
field values. For the supported pipeline stages, see
`updateOne-behavior-aggregation-pipeline`.

### Example 1

The following examples uses the aggregation pipeline to modify a field
using the values of the other fields in the document.

Create a ``students`` collection with the following documents:

```javascript
db.students.insertMany( [
   { _id: 1, student: "Skye", points: 75, commentsSemester1: "great at math", commentsSemester2: "loses temper", lastUpdate: ISODate("2019-01-01T00:00:00Z") },
   { _id: 2, student: "Elizabeth", points: 60, commentsSemester1: "well behaved", commentsSemester2: "needs improvement", lastUpdate: ISODate("2019-01-01T00:00:00Z") }
] )
```

Assume that instead of separate ``commentsSemester1`` and ``commentsSemester2`` 
fields in the first document, you want to gather these into a ``comments`` field,
like the second document. The following update operation uses an
aggregation pipeline to:

- add the new ``comments`` field and set the ``lastUpdate`` field.

- remove the ``commentsSemester1`` and ``commentsSemester2`` fields for all 
  documents in the collection.

Make sure that the filter in the update command targets a unique document. The
field ``id`` in the code below is an example of such a filter: 

```javascript
db.students.updateOne(
   { _id: 1 },
   [
      { $set: { status: "Modified", comments: [ "$commentsSemester1", "$commentsSemester2" ], lastUpdate: "$$NOW" } },
      { $unset: [ "commentsSemester1", "commentsSemester2" ] }
   ]
)
```

> **Note:** 

   .. include:: /includes/set-aggregation-versus-update.rst

First Stage
   The `$set` stage:
   
   - creates a new array field ``comments`` whose elements are the current
     content of the ``commentsSemester1`` and ``commentsSemester2``
     fields and

   - sets the field ``lastUpdate`` to the value of the aggregation
     variable :variable:`NOW`. The aggregation variable
     :variable:`NOW` resolves to the current datetime value and remains
     the same throughout the pipeline. To access aggregation
     variables, prefix the variable with double dollar signs ``$$``
     and enclose in quotes.
   

Second Stage
   The `$unset` stage removes the ``commentsSemester1`` and 
   ``commentsSemester2`` fields.

After the command, the collection contains the following documents:

```javascript
{ _id: 2, student: "Elizabeth", status: "Modified", points: 60, lastUpdate: ISODate("2020-01-23T05:11:45.784Z"), comments: [ "well behaved", "needs improvement" ] }
{ _id: 1, student: 'Skye', points: 75, commentsSemester1: 'great at math', commentsSemester2: 'loses temper', lastUpdate: ISODate("2019-01-01T00:00:00.000Z") }
```

### Example 2

The aggregation pipeline allows the update to perform conditional
updates based on the current field values and use current field
values to calculate a separate field value.

For example, create a ``students3`` collection with the following documents:

```javascript
db.students3.insertMany( [
   { _id: 1, tests: [ 95, 92, 90 ], average: 92, grade: "A", lastUpdate: ISODate("2020-01-23T05:18:40.013Z") },
   { _id: 2, tests: [ 94, 88, 90 ], average: 91, grade: "A", lastUpdate: ISODate("2020-01-23T05:18:40.013Z") },
   { _id: 3, tests: [ 70, 75, 82 ], lastUpdate: ISODate("2019-01-01T00:00:00Z") }
] )
```

The third document ``_id: 3`` is missing the ``average`` and ``grade``
fields. Using an aggregation pipeline, you can update the document with
the calculated grade average and letter grade.

```javascript
db.students3.updateOne(
   { _id: 3 },
   [
     { $set: { average: { $trunc: [  { $avg: "$tests" }, 0 ] }, lastUpdate: "$$NOW" } },
     { $set: { grade: { $switch: {
                           branches: [
                               { case: { $gte: [ "$average", 90 ] }, then: "A" },
                               { case: { $gte: [ "$average", 80 ] }, then: "B" },
                               { case: { $gte: [ "$average", 70 ] }, then: "C" },
                               { case: { $gte: [ "$average", 60 ] }, then: "D" }
                           ],
                           default: "F"
     } } } }
   ]
)
```

> **Note:** 

   The ``$set`` used in the pipeline refers to the aggregation stage
   `$set`, and not the update operators `$set`.

First Stage
   The `$set` stage:
   
   - calculates a new field ``average`` based on the average of the
     ``tests`` field. See :group:`$avg` for more information on the
     ``$avg`` aggregation operator and `$trunc` for more
     information on the ``$trunc`` truncate aggregation operator.
     
   - sets the field ``lastUpdate`` to the value of the aggregation
     variable :variable:`NOW`. The aggregation variable
     :variable:`NOW` resolves to the current datetime value and remains
     the same throughout the pipeline. To access aggregation
     variables, prefix the variable with double dollar signs ``$$``
     and enclose in quotes.

Second Stage
   The `$set` stage calculates a new field ``grade`` based on
   the ``average`` field calculated in the previous stage. See
   `$switch` for more information on the ``$switch``
   aggregation operator.

After the command, the collection contains the following documents:

```javascript
{ _id: 1, tests: [ 95, 92, 90 ], average: 92, grade: "A", lastUpdate: ISODate("2020-01-23T05:18:40.013Z") }
{ _id: 2, tests: [ 94, 88, 90 ], average: 91, grade: "A", lastUpdate: ISODate("2020-01-23T05:18:40.013Z") }
{ _id: 3, tests: [ 70, 75, 82 ], lastUpdate: ISODate("2020-01-24T17:33:30.674Z"), average: 75, grade: "C" }
```

.. seealso::

   `/tutorial/update-documents-with-aggregation-pipeline`

.. _updateOne-example-update-with-upsert:

### Update with Upsert

The ``restaurant`` collection contains the following documents:

```javascript
db.restaurant.insertMany( [
   { _id: 1, name: "Central Perk Cafe", Borough: "Manhattan", violations: 3 },
   { _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
   { _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: "0" }
] )
```

The following operation attempts to update the document with 
``name : "Pizza Rat's Pizzaria"``, while ``upsert: true`` :

```javascript
try {
   db.restaurant.updateOne( 
      { "name" : "Pizza Rat's Pizzaria" },
      { $set: {"_id" : 4, "violations" : 7, "borough" : "Manhattan" } }, 
      { upsert: true }
   );
} catch (e) {
   print(e);
}
```

Since ``upsert:true`` the document is ``inserted`` based on the ``filter`` and 
``update`` criteria. The operation returns:

```javascript
{
   "acknowledged" : true,
   "matchedCount" : 0,
   "modifiedCount" : 0,
   "upsertedId" : 4,
   "upsertedCount": 1
}
```

The collection now contains the following documents:

```javascript
{ _id: 1, name: "Central Perk Cafe", Borough: "Manhattan", violations: 3 },
{ _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
{ _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 4 },
{ _id: 4, name: "Pizza Rat's Pizzaria", Borough: "Manhattan", violations: 7 }
```

The ``name`` field was filled in using the ``filter`` criteria, while the 
``update`` operators were used to create the rest of the document.

The following operation updates the first document with ``violations`` that 
are greater than ``10``:

```javascript
try {
   db.restaurant.updateOne( 
      { "violations" : { $gt: 10} }, 
      { $set: { "Closed" : true } }, 
      { upsert: true }
   );
} catch (e) {
   print(e);
}
```

The operation returns:

```javascript
{
   "acknowledged" : true,
   "matchedCount" : 0,
   "modifiedCount" : 0,
   "upsertedId" : ObjectId("56310c3c0c5cbb6031cafaea")
}
```

The collection now contains the following documents:

```javascript
{ _id: 1, name: "Central Perk Cafe", Borough: "Manhattan", violations: 3 },
{ _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
{ _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 4 },
{ _id: 4, name: "Pizza Rat's Pizzaria", Borough: "Manhattan", violations: 7 }
{ _id: ObjectId("56310c3c0c5cbb6031cafaea"), Closed: true }
```

Since no documents matched the filter, and ``upsert`` was ``true``, 
``updateOne`` inserted the document with a generated 
``_id`` and the ``update`` criteria only.

.. _updateOne-example-update-with-write-concern:

### Update with Write Concern

Given a three member replica set, the following operation specifies a 
``w`` of ``majority``, ``wtimeout`` of ``100``:

```javascript
try {
   db.restaurant.updateOne(
       { "name" : "Pizza Rat's Pizzaria" },
       { $inc: { "violations" : 3}, $set: { "Closed" : true } },
       { w: "majority", wtimeout: 100 }
   );
} catch (e) {
   print(e);
}
```

If the primary and at least one secondary acknowledge each write operation 
within 100 milliseconds, it returns:

```javascript
{ "acknowledged" : true, "matchedCount" : 1, "modifiedCount" : 1 }
```

If the acknowledgment takes longer than the ``wtimeout`` limit, the following 
exception is thrown:

```javascript
WriteConcernError({
   "code" : 64,
   "errmsg" : "waiting for replication timed out",
   "errInfo" : {
     "wtimeout" : true,
     "writeConcern" : {
       "w" : "majority",
       "wtimeout" : 100,
       "provenance" : "getLastErrorDefaults"
     }
   }
})
```

The following table explains the possible values of
``errInfo.writeConcern.provenance``:

### Update with Sort

.. versionadded:: 8.0

The following example deactivates the lowest rated active user:

```javascript
db.people.updateOne(
   { state: "active" },
   { $set: { state: "inactive" } },
   { sort: { rating: 1 } }
)
```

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
db.myColl.updateOne(
   { category: "cafe" },
   { $set: { status: "Updated" } },
   { collation: { locale: "fr", strength: 1 } }
);
```

.. _updateOne-arrayFilters:

### Specify ``arrayFilters`` for an Array Update Operations

### Update Elements Match ``arrayFilters`` Criteria

Create a collection ``students`` with the following documents:

```javascript
db.students.insertMany( [
   { _id: 1, grades: [ 95, 92, 90 ] },
   { _id: 2, grades: [ 98, 100, 102 ] },
   { _id: 3, grades: [ 95, 110, 100 ] }
] )
```

To modify all elements that are greater than or equal to ``100`` in the
``grades`` array, use the filtered positional operator
:update:`$[\<identifier\>]` with the ``arrayFilters`` option in the
``db.collection.updateOne`` method:

```javascript
db.students.updateOne(
   { grades: { $gte: 100 } },
   { $set: { "grades.$[element]" : 100 } },
   { arrayFilters: [ { "element": { $gte: 100 } } ] }
)
```

The operation updates the ``grades`` field of a single document, and
after the operation, the collection has the following documents:

```javascript
{ _id: 1, grades: [ 95, 92, 90 ] }
{ _id: 2, grades: [ 98, 100, 100 ] }
{ _id: 3, grades: [ 95, 110, 100 ] }
```

### Update Specific Elements of an Array of Documents

Create a collection ``students2`` with the following documents:

```javascript
db.students2.insertMany( [
   {
      _id: 1,
      grades: [
         { grade: 80, mean: 75, std: 6 },
         { grade: 85, mean: 90, std: 4 },
         { grade: 85, mean: 85, std: 6 }
      ]
   },
   {
      _id: 2,
      grades: [
         { grade: 90, mean: 75, std: 6 },
         { grade: 87, mean: 90, std: 3 },
         { grade: 85, mean: 85, std: 4 }
      ]
   }
] )
```

To modify the value of the ``mean`` field for all elements in the
``grades`` array where the grade is greater than or equal to ``85``,
use the filtered positional operator :update:`$[\<identifier\>]` with
the ``arrayFilters`` in the ``db.collection.updateOne`` method:

```javascript
db.students2.updateOne(
   { },
   { $set: { "grades.$[elem].mean" : 100 } },
   { arrayFilters: [ { "elem.grade": { $gte: 85 } } ] }
)
```

The operation updates the array of a single document, and after the
operation, the collection has the following documents:

```javascript
{
   _id: 1,
   grades: [
      { grade: 80, mean: 75, std: 6 },
      { grade: 85, mean: 100, std: 4 },
      { grade: 85, mean: 100, std: 6 } 
    ]
}
{
   _id: 2,
   grades: [
      { grade: 90, mean: 75, std: 6 },
      { grade: 87, mean: 90, std: 3 },
      { grade: 85, mean: 85, std: 4 }
   ]
}
```

.. _ex-update-one-hint:

### Specify ``hint`` for Update Operations

Create a sample ``students`` collection with the following documents:

```javascript
db.students.insertMany( [
   { _id: 1, student: "Richard", grade: "F", points:  0,  comments1: null, comments2: null },
   { _id: 2, student: "Jane", grade: "A", points: 60,  comments1: "well behaved", comments2: "fantastic student" },
   { _id: 3, student: "Ronan", grade: "F", points:  0,  comments1: null, comments2: null },
   { _id: 4, student: "Noah", grade: "D", points: 20,  comments1: "needs improvement", comments2: null },
   { _id: 5, student: "Adam", grade: "F", points:  0,  comments1: null, comments2: null },
   { _id: 6, student: "Henry", grade: "A", points: 86,  comments1: "fantastic student", comments2: "well behaved" }
] )
```

Create the following indexes on the collection:

```javascript
db.students.createIndex( { grade: 1 } )
db.students.createIndex( { points: 1 } )
```

The following update operation explicitly hints to use the index ``{
grade: 1 }``:

> **Note:** 

   If you specify an index that does not exist, the operation errors.

```javascript
db.students.updateOne(
   { "points": { $lte: 20 }, "grade": "F" }, 
   { $set: { "comments1": "failed class" } },
   { hint: { grade: 1 } }
)
```

The update command returns the following:

```javascript
{ "acknowledged" : true, "matchedCount" : 1, "modifiedCount" : 1 }
```

> **Note:** 
   Even though 3 documents match the criteria of the update, ``updateOne`` only
   modifies the first document it finds. Therefore, even though the students 
   Richard, Ronan, and Adam all meet the criteria, only Richard is updated.

To see the index used, run `explain` on the operation:

```javascript
db.students.explain().update(
   { "points": { $lte: 20 }, "grade": "F" },
   { $set: { "comments1": "failed class" } },
   { multi: true, hint: { grade: 1 } }
)
```

### Write Concern Errors in Sharded Clusters

.. |cmd| replace:: ``db.collection.updateOne()``

.. versionchanged:: 8.1.2

When |cmd| executes on :program:`mongos` in a sharded cluster, a ``writeConcernError`` is 
always reported in the response, even when one or more other errors occur. 
In previous releases, other errors sometimes caused |cmd| to not report write concern errors.

For example, if a document fails validation, triggering a ``DocumentValidationFailed`` error,
and a write concern error also occurs, both the ``DocumentValidationFailed`` error and the 
``writeConcernError`` are returned in the top-level field of the response.

.. _updateOne-example-user-roles-system-variable:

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
   
      .. include:: /includes/user-roles-system-variable-update-one-example.rst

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
   
      .. include:: /includes/user-roles-system-variable-update-one-example.rst

The previous example does not update any documents.

.. seealso::

   To update multiple documents, see
   `db.collection.updateMany()`.
