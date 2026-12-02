============================

# Bulk.find() (mongosh method)

> **Note:** 

   MongoDB also provides the `Mongo.bulkWrite()` method for 
   performing bulk write operations.

## Description

.. method:: Bulk.find(<query>)

   Specifies a query condition for an update or a remove operation.

   `Bulk.find()` accepts the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``query``
   
        - document
   
        - Specifies a query condition using `query-selectors` to select
          documents for an update or a remove operation. To specify all documents,
          use an empty document ``{}``.
          
          With update operations, the sum of the query document and the update
          document must be less than or equal to the :limit:`maximum BSON
          document size <BSON Document Size>`.
          
          With remove operations, the query document must be less than or equal
          to the :limit:`maximum BSON document size <BSON Document Size>`.
          
          
   

   Use `Bulk.find()` with the following write operations:

   - `Bulk.find.removeOne()`

   - `Bulk.find.remove()`

   - `Bulk.find.replaceOne()`

   - `Bulk.find.updateOne()`

   - `Bulk.find.update()`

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

The following example initializes a `Bulk()` operations builder
for the ``items`` collection and adds a remove operation and an update
operation to the list of operations. The remove operation and the
update operation use the `Bulk.find()` method to specify a
condition for their respective actions:

```javascript
var bulk = db.items.initializeUnorderedBulkOp();
bulk.find( { status: "D" } ).delete();
bulk.find( { status: "P" } ).update( { $set: { points: 0 } } )
bulk.execute();
```

.. seealso::

   - `db.collection.initializeUnorderedBulkOp()`
   - `db.collection.initializeOrderedBulkOp()`
   - `Bulk.execute()`
