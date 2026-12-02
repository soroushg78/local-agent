============================================

# db.collection.unhideIndex() (mongosh method)

## Definition

.. method:: db.collection.unhideIndex()

   .. |dbcommand| replace:: ``index.hidden`` collection option set using the
      `collMod` command

   Unhides an existing index from the query planner. Once unhidden, the
   indexes are immediately available for use.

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
db.collection.unhideIndex(<index>)
```

### Parameters

The `db.collection.unhideIndex()` method takes the following
parameter:

The `db.collection.unhideIndex()` is a `mongosh` shell
wrapper for the `collMod` command.

## Behavior

### Index Modifications Reset Statistics

Unhiding a hidden index resets its `$indexStats`.

### No-op

Unhiding an already unhidden index has no effect on the index. However,
the operation will still generate an empty oplog entry.

## Required Access

If the deployment enforces authentication/authorization, you must have
the :authaction:`collMod` privilege in the collection's database.

The built-in role :authrole:`dbAdmin` provides the required privileges.

## Example

The following example unhides an existing index.

First, use `db.collection.createIndex()` to create a hidden
index:

```javascript
db.restaurants.createIndex( { borough: 1, ratings: 1 }, { hidden: true } );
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

The index option ``hidden`` is only returned if the value is ``true``.

To unhide the index, you can specify either the index key specification
document or the index name to the `db.collection.unhideIndex()`
method. The following specifies the index name:

```javascript
db.restaurants.unhideIndex( "borough_1_ratings_1" );
```

To verify, run `db.collection.getIndexes()` on the
``restaurants`` collection:

```javascript
db.restaurants.getIndexes()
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
      "name" : "borough_1_ratings_1"
   }
]
```

The index option ``hidden`` no longer appears as part of the
``borough_1_ratings_1`` index since the field is only returned if the
value is ``true``.

.. seealso::

   - `db.collection.hideIndex()`
   - `db.collection.createIndex()`
