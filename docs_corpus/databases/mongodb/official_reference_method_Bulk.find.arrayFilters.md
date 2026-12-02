=========================================

# Bulk.find.arrayFilters() (mongosh method)

## Description

.. method:: Bulk.find.arrayFilters(<array of filter documents>)

   Determines which array elements to modify for an update operation on
   an array field:

   .. code-block:: javascript

      Bulk.find(<query>).arrayFilters([ <filter1>, ... ]).updateOne(<update>);
      Bulk.find(<query>).arrayFilters([ <filter1>, ... ]).update(<update>);

   .. include:: /includes/extracts/arrayFilters-details.rst

   Append to `Bulk.find()` method to specify the array filters
   for the `~Bulk.find.updateOne()` and
   `~Bulk.find.update()` operations.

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

```javascript
var bulk = db.coll.initializeUnorderedBulkOp();
bulk.find({}).arrayFilters( [ { "elem.grade": { $gt: 85 } } ] ).updateOne( { $set: { "grades.$[elem].mean" : 70 } } );
bulk.execute();
```

.. seealso::

   - `db.collection.initializeUnorderedBulkOp()`
   - `db.collection.initializeOrderedBulkOp()`
   - `Bulk.find.update()`
   - `Bulk.find.updateOne()`
   - `Bulk.execute()`
   - `All Bulk Methods`
