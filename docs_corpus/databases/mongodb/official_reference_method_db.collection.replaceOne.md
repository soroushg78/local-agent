===========================================

# db.collection.replaceOne() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/write-operations/modify/#replace
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/replace-documents/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/write-operations/modify/#replace-operation
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_replace_one.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#aab60cdcd514501f02748d484e6c21c3f
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/replace/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/write-operations/modify/#replace-a-document
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/modify/#replace
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/write/replace/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/write-ops/#replace-a-document
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/modify/#replace
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/replace/#replace-operation
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/crud/#standard
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/change/#replace-a-document
      :id: rust

## Definition

.. method:: db.collection.replaceOne(filter, replacement, options)

   .. |dbcommand| replace:: `update` command

   Replaces a single document within the collection based on the filter.

   :returns:

     A document containing:

     - A boolean ``acknowledged`` as ``true`` if the operation ran with
       :term:`write concern` or ``false`` if write concern was disabled
     - ``matchedCount`` containing the number of matched documents
     - ``modifiedCount`` containing the number of modified documents
     - ``upsertedId`` containing the ``_id`` for the upserted document

## Compatibility

.. |operator-method| replace:: ``db.collection.replaceOne()``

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

.. versionchanged:: 8.0

The `~db.collection.replaceOne()` method has the following form:

```javascript
db.collection.replaceOne(
   <filter>,
   <replacement>,
   {
      upsert: <boolean>,
      writeConcern: <document>,
      collation: <document>,
      hint: <document|string>,
      sort: <document>
   }
)
```

The `~db.collection.replaceOne()` method takes the following
parameters:

       

## Behavior

`~db.collection.replaceOne()` replaces the first matching document in
the collection that matches the ``filter``, using the ``replacement``
document.

### ``upsert``

If ``upsert: true`` and no documents match the ``filter``,
`db.collection.replaceOne()` creates a new document based on
the ``replacement`` document.

.. versionchanged:: 8.0

   If you specify ``upsert: true`` on a sharded collection, you
   do **not** need to include the full shard key in the ``filter``. 

For additional `db.collection.replaceOne()` behavior on
a sharded collection, see `replaceOne-sharded-collection`.

See `replaceOne-example-replace-with-upsert`.

.. _replaceOne-capped-collection:

### Capped Collections

.. _replaceOne-timeseries-collection:

### Time Series Collections

You cannot use the `~db.collection.replaceOne()` method on a
:term:`time series collection`.

.. _replaceOne-sharded-collection:

### Sharded Collections

`db.collection.replaceOne()` attempts to target a single shard, first by 
using the query filter. If the operation cannot target a single shard by the 
query filter, it then attempts to target by the replacement document. 

In earlier versions, the operation attempts to target using the
replacement document.

### Shard Key Requirements In Replacement Document

The replacement document does not need to include the shard key. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

.. _replaceOne-sharded-upsert:

### ``upsert`` on a Sharded Collection

Starting in MongoDB 8.0, a `db.collection.replaceOne()`
operation that includes ``upsert: true`` on a sharded collection
does **not** need to include the full shard key in the
``filter``.

.. _replaceOne-shard-key-modification:

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

> **Note:** 

   Documents in sharded collections can be missing the shard key fields. 
   Take precaution to avoid accidentally removing the shard key when changing 
   a document's shard key value.

To modify the **existing** shard key value with
`db.collection.replaceOne()`:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :doc:`transaction
  </core/transactions>` or as a :doc:`retryable write
  </core/retryable-writes>`. 

- You :red:`must` include an equality :ref:`filter
  <replace-one-filter>` on the full shard key.

.. _replaceOne-missing-shard-key:

### Missing Shard Key

Documents in a sharded collection can be
`missing the shard key fields`. To use
`db.collection.replaceOne()` to set the document's
**missing** shard key, you :red:`must` run on a
`~bin.mongos`. Do :red:`not` issue the operation directly on
the shard.

In addition, the following requirements also apply:

> **Note:** 

   .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

See also:

- `replaceOne-sharded-upsert`

- `shard-key-missing`

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: `db.collection.replaceOne()`

## Examples

.. _replaceOne-example-update:

### Replace

The ``restaurant`` collection contains the  following documents:

```javascript
db.restaurant.insertMany ( [ 
   { _id: 1, name: "Central Perk Cafe", Borough: "Manhattan" },
   { _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
   { _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 0 }
] )
```

The following operation replaces a single document where
``name: "Central Perk Cafe"``:

```javascript
try {
   db.restaurant.replaceOne(
      { "name" : "Central Perk Cafe" },
      { "name" : "Central Pork Cafe", "Borough" : "Manhattan" }
   );
} catch (e){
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
`replaceOne-example-replace-with-upsert`

.. _replaceOne-example-replace-with-upsert:

### Replace with Upsert

The ``restaurant`` collection contains the following documents:

```javascript
db.restaurant.insertMany( [ 
   { _id: 1, name: "Central Perk Cafe", Borough: "Manhattan",  violations: 3 },
   { _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
   { _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 0 }
] )
```

The following operation attempts to replace the document with
``name : "Pizza Rat's Pizzaria"``, with ``upsert : true``:

```javascript
try {
   db.restaurant.replaceOne(
      { "name" : "Pizza Rat's Pizzaria" },
      { "_id": 4, "name" : "Pizza Rat's Pizzaria", "Borough" : "Manhattan", "violations" : 8 },
      { upsert: true }
   );
} catch (e){
   print(e);
}
```

Since ``upsert : true`` the document is inserted based on the
``replacement`` document. The operation returns:

```javascript
{
   "acknowledged" : true,
   "matchedCount" : 0,
   "modifiedCount" : 0,
   "upsertedId" : 4
}
```

The collection now contains the following documents:

```javascript
{ _id: 1, name: "Central Perk Cafe", Borough: "Manhattan", violations: 3 },
{ _id: 2, name: "Rock A Feller Bar and Grill", Borough: "Queens", violations: 2 },
{ _id: 3, name: "Empire State Pub", Borough: "Brooklyn", violations: 0 },
{ _id: 4, name: "Pizza Rat's Pizzaria", Borough: "Manhattan", violations: 8 }
```

.. _replaceOne-example-replace-with-write-concern:

### Replace with Write Concern

Given a three member replica set, the following operation specifies a
``w`` of ``majority`` and ``wtimeout`` of ``100``:

```javascript
try {
   db.restaurant.replaceOne(
       { "name" : "Pizza Rat's Pizzaria" },
       { "name" : "Pizza Rat's Pub", "Borough" : "Manhattan", "violations" : 3 },
       { w: "majority", wtimeout: 100 }
   );
} catch (e) {
   print(e);
}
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
db.myColl.replaceOne(
   { category: "cafe", status: "a" },
   { category: "cafÉ", status: "Replaced" },
   { collation: { locale: "fr", strength: 1 } }

);
```

.. _ex-replace-one-hint:

### Specify ``hint`` for ``replaceOne``

Create a sample ``members`` collection with the following documents:

```javascript
db.members.insertMany( [
   { _id: 1, member: "abc123", status: "P", points:  0,  misc1: null, misc2: null },
   { _id: 2, member: "xyz123", status: "A", points: 60,  misc1: "reminder: ping me at 100pts", misc2: "Some random comment" },
   { _id: 3, member: "lmn123", status: "P", points:  0,  misc1: null, misc2: null },
   { _id: 4, member: "pqr123", status: "D", points: 20,  misc1: "Deactivated", misc2: null },
   { _id: 5, member: "ijk123", status: "P", points:  0,  misc1: null, misc2: null },
   { _id: 6, member: "cde123", status: "A", points: 86,  misc1: "reminder: ping me at 100pts", misc2: "Some random comment" }
] )
```

Create the following indexes on the collection:

```javascript
db.members.createIndex( { status: 1 } )
db.members.createIndex( { points: 1 } )
```

The following update operation explicitly hints to use the index ``{
status: 1 }``:

> **Note:** 

   If you specify an index that does not exist, the operation errors.

```javascript
db.members.replaceOne(
   { "points": { $lte: 20 }, "status": "P" }, 
   { "misc1": "using index on status", status: "P", member: "replacement", points: "20"},
   { hint: { status: 1 } }
)
```

The operation returns the following:

```javascript
{ "acknowledged" : true, "matchedCount" : 1, "modifiedCount" : 1 }
```

To view the indexes used, you can use the `$indexStats` pipeline:

```javascript
db.members.aggregate( [ { $indexStats: { } }, { $sort: { name: 1 } } ] )
```

.. _replaceOne-example-sort:

### Replace One Document and Use a Sort

Create the following ``restaurantsSort`` collection:

```javascript
db.restaurantsSort.insertMany( [
   { _id: 1, name: "Pizza Place", rating: 4, violations: 2 },
   { _id: 2, name: "Burger Joint", rating: 3, violations: 5 },
   { _id: 3, name: "Taco Shop", rating: 4, violations: 1 }
] )
```

The following example replaces ``"Pizza Place"`` with ``"Clean Eats"``:

```javascript
db.restaurantsSort.replaceOne(
   // Find restaurants with a rating of 4
   { rating: 4 },

   // Replace the found restaurant with Clean Eats
   { name: "Clean Eats", rating: 4, violations: 2 },

   // Sort restaurants found by the most violations with a descending sort
   { sort: { violations: -1 } }
)
```

The example:

- Finds restaurants with a ``rating`` of ``4``, which are ``"Pizza
  Place"`` and ``"Taco Shop"``.
- Sorts the found restaurants by ``violations`` in descending order,
  which places ``"Pizza Place"`` in the first position.
- Replaces ``"Pizza Place"`` with ``"Clean Eats"``.

The following query returns the restaurants:

```javascript
db.restaurantsSort.find()
```

Output shows ``"Pizza Place"`` was replaced with ``"Clean Eats"``:

```javascript
[
   { _id: 1, name: 'Clean Eats', rating: 4, violations: 2 },
   { _id: 2, name: 'Burger Joint', rating: 3, violations: 5 },
   { _id: 3, name: 'Taco Shop', rating: 4, violations: 1 }
]
```
