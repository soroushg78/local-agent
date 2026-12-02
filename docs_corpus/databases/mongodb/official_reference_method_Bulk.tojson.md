==============================

# Bulk.toJSON() (mongosh method)

.. method:: Bulk.toJSON()

   Returns a JSON document that contains the number of operations and
   batches in the `Bulk()` object.

## Compatibility

This command is available in deployments hosted in the following
environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

## Example

The following initializes a `Bulk()` operations builder on the
``items`` collection, adds a series of write operations, and calls
`Bulk.toJSON()` on the ``bulk`` builder object.

```javascript
var bulk = db.items.initializeOrderedBulkOp();
bulk.insert( { item: "abc123", status: "A", defaultQty: 500, points: 5 } );
bulk.insert( { item: "ijk123", status: "A", defaultQty: 100, points: 10 } );
bulk.find( { status: "D" } ).deleteOne();
bulk.toJSON();
```

The `Bulk.toJSON()` returns the following JSON document

```javascript
{
  acknowledged: true,
  insertedCount: 2,
  insertedIds: [
    { index: 0, _id: ObjectId("627bf77e5e19ff3518448887") },
    { index: 1, _id: ObjectId("627bf77e5e19ff3518448888") }
  ],
  matchedCount: 0,
  modifiedCount: 0,
  deletedCount: 0,
  upsertedCount: 0,
  upsertedIds: []
}
```

.. seealso::

   `Bulk()`
