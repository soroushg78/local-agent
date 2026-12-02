.. _collection-hide-index:

# db.collection.hideIndex() (mongosh method)

## Definition

.. method:: db.collection.hideIndex()

   .. |dbcommand| replace:: ``index.hidden`` collection option set
      using the `collMod` command

   Hides an existing index from the query planner. An :ref:`index
   hidden from the query planner <index-type-hidden>` is not evaluated
   as part of query plan selection.
   
   By hiding an index from the planner, you can evaluate the
   potential impact of dropping an index without actually dropping the
   index. If the impact is negative, you can unhide the index
   instead of having to recreate a dropped index. And because indexes
   are fully maintained while hidden, the indexes are immediately
   available for use once unhidden.
   
   For details, see `index-type-hidden`.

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

```javascript
db.collection.hideIndex(<index>)
```

### Parameters

The `db.collection.hideIndex()` method takes the following
parameter:

The `db.collection.hideIndex()` is a `mongosh` shell
wrapper for the `collMod` command.

## Behavior

### Feature Compatibility Version

To hide an index, you must have :ref:`featureCompatibilityVersion
<view-fcv>` set to ``{+minimum-lts-version+}`` or greater. 

### Restrictions

You cannot hide the ``_id`` index.

### Index Modifications Reset Statistics

Hiding an unhidden index resets its `$indexStats`.

### No-op

Hiding an already hidden index has no effect on the index. However, the
operation will still generate an empty oplog entry.

## Access Control

If the deployment enforces authentication/authorization, you must have
the :authaction:`collMod` privilege in the collection's database.

The built-in role :authrole:`dbAdmin` provides the required privileges.

## Example

The following example hides an existing index.

First, use `db.collection.createIndex()` to create an index
without hiding:

```javascript
db.restaurants.createIndex( { borough: 1, ratings: 1 } );
```

To hide the index, you can specify either the index key specification
document or the index name to the `db.collection.hideIndex()`
method. The following specifies the index name:

```javascript
db.restaurants.hideIndex( "borough_1_ratings_1" );
```

To verify, run `db.collection.getIndexes()` on the
``restaurants`` collection:

```javascript
db.restaurants.getIndexes();
```

The operation returns the following information:

```javascript
[
   {
      "v" : 2,
      "key" : {
         "_id" : 1
      },
      "name" : "_id_"
   },
   {
      "v" : 2,
      "key" : {
         "borough" : 1,
         "ratings" : 1
      },
      "name" : "borough_1_ratings_1",
      "hidden" : true
   }
]
```

The ``hidden`` index option is only returned if the value is ``true``.

.. seealso::

   - `db.collection.unhideIndex()`
   - `db.collection.createIndex()`
