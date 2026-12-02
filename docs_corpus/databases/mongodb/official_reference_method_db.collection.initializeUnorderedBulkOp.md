==========================================================

# db.collection.initializeUnorderedBulkOp() (mongosh method)

> **Note:** 

   MongoDB also provides the `Mongo.bulkWrite()` method for 
   performing bulk write operations.

## Definition

.. method:: db.collection.initializeUnorderedBulkOp()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Initializes and returns a new `Bulk()` operations builder
   for a collection. The builder constructs an *unordered* list of
   write operations that MongoDB executes in bulk.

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

## Behavior

### Order of Operation

With an *unordered* operations list, MongoDB can execute in parallel
the write operations in the list and in any order. If the order of
operations matter, use
`db.collection.initializeOrderedBulkOp()` instead.

### Execution of Operations

When executing an :method:`unordered
<db.collection.initializeUnorderedBulkOp()>` list of operations,
MongoDB groups the operations. With an unordered bulk operation, the
operations in the list may be reordered to increase performance. As
such, applications should not depend on the ordering when performing
`unordered` bulk
operations.

`Bulk()` operations in `~bin.mongosh` and comparable
methods in the drivers do not have a limit for the number of operations
in a group. To see how the operations are grouped for bulk operation
execution, call `Bulk.getOperations()` *after* the execution.

.. seealso::

   - :limit:`Write Command Batch Limit Size`

### Error Handling

If an error occurs during the processing of one of the write
operations, MongoDB will continue to process remaining write operations
in the list.

## Example

The following initializes a `Bulk()` operations builder and
adds a series of insert operations to add multiple documents:

```javascript
var bulk = db.users.initializeUnorderedBulkOp();
bulk.insert( { user: "abc123", status: "A", points: 0 } );
bulk.insert( { user: "ijk123", status: "A", points: 0 } );
bulk.insert( { user: "mop123", status: "P", points: 0 } );
bulk.execute();
```

.. seealso::

   - `db.collection.initializeOrderedBulkOp()`
   - `Bulk()`
   - `Bulk.insert()`
   - `Bulk.execute()`
