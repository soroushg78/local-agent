===============================

# Bulk.execute() (mongosh method)

> **Note:** 
   
   MongoDB also provides `db.collection.bulkWrite()` for 
   performing bulk write operations.

## Description

.. method:: Bulk.execute()

   Executes the list of operations built by the `Bulk()`
   operations builder.

   `Bulk.execute()` accepts the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
   
      * - ``writeConcern``
        - document
        - Optional. `write concern`
          document for the bulk operation as a whole. Omit to use
          default. For a standalone `~bin.mongod` server, the
          write concern defaults to ``{ w: majority }``. With a replica
          set, the default write concern is ``{ w: majority }`` unless
          modified as part of the :ref:`replica set configuration
          <repl-set-modify-default-write-concern>`, or potentially if
          the replica set contains
          `multiple arbiters`.
          
          See `bulk-execute-ex-write-concern` for an example.
          
          .. include:: /includes/extracts/transactions-operations-write-concern.rst
          
          
   
   :returns: A `BulkWriteResult` object that contains the
      status of the operation.

   After execution, you cannot re-execute the `Bulk()`
   object without reinitializing. See
   `db.collection.initializeUnorderedBulkOp()` and
   `db.collection.initializeOrderedBulkOp()`.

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

.. _bulk-execute-behavior:

## Behavior

### Ordered Operations

When executing an :method:`ordered
<db.collection.initializeOrderedBulkOp()>` list of operations, MongoDB
groups the operations by the :data:`operation type <batchType>` and
contiguity; i.e. *contiguous* operations of the same type are grouped
together. For example, if an ordered list has two insert operations
followed by an update operation followed by another insert operation,
MongoDB groups the operations into three separate groups: first group
contains the two insert operations, second group contains the update
operation, and the third group contains the last insert operation. This
behavior is subject to change in future versions.

`Bulk()` operations in `~bin.mongosh` and comparable
methods in the drivers do not have a limit for the number of operations
in a group. To see how the operations are grouped for bulk operation
execution, call `Bulk.getOperations()` *after* the execution.

.. seealso::

   - :limit:`Write Command Batch Limit Size`

Executing an :method:`ordered
<db.collection.initializeOrderedBulkOp()>` list of operations on a
sharded collection will generally be slower than executing an
`unordered` list
since with an ordered list, each operation must wait for the previous
operation to finish.

### Unordered Operations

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

### Transactions

For `Bulk.insert()` operations, the collection must already exist.

For `Bulk.find.upsert()`, if the operation results in an
upsert, the collection must already exist.

.. |operation| replace:: `Bulk()`

## Examples

### Execute Bulk Operations

The following initializes a `Bulk()` operations builder on the
``items`` collection, adds a series of insert operations, and executes
the operations:

```javascript
var bulk = db.items.initializeUnorderedBulkOp();
bulk.insert( { item: "abc123", status: "A", defaultQty: 500, points: 5 } );
bulk.insert( { item: "ijk123", status: "A", defaultQty: 100, points: 10 } );
bulk.execute( );
```

The operation returns the following `BulkWriteResult()` object:

```javascript
BulkWriteResult({
  acknowledged: true,
  insertedCount: 2,
  insertedIds: {
    '0': ObjectId("64e61e3b84ff8808cd43a92c"),
    '1': ObjectId("64e61e3b84ff8808cd43a92d")
  },
  matchedCount: 0,
  modifiedCount: 0,
  deletedCount: 0,
  upsertedCount: 0,
  upsertedIds: {}
})
```

For details on the return object, see `BulkWriteResult()`. For
details on the batches executed, see `Bulk.getOperations()`.

.. _bulk-execute-ex-write-concern:

### Override Default Write Concern

The following operation to a replica set specifies a :ref:`write
concern <write-concern>` of ``"w: 1"`` with a ``wtimeout`` of 5000 
milliseconds such that the method returns after the writes propagate 
to a majority of the voting replica set members or the method times out 
after five seconds.

```javascript
var bulk = db.items.initializeUnorderedBulkOp();
bulk.insert( { item: "efg123", status: "A", defaultQty: 100, points: 0 } );
bulk.insert( { item: "xyz123", status: "A", defaultQty: 100, points: 0 } );
bulk.execute( { w: 1, wtimeout: 5000 } );
```

The operation returns the following `BulkWriteResult()` object:

```javascript
BulkWriteResult({
  acknowledged: true,
  insertedCount: 2,
  insertedIds: {
    '0': ObjectId("64e61e3b84ff8808cd43a92c"),
    '1': ObjectId("64e61e3b84ff8808cd43a92d")
  },
  matchedCount: 0,
  modifiedCount: 0,
  deletedCount: 0,
  upsertedCount: 0,
  upsertedIds: {}
})
```

.. see::

   `Bulk()` for a listing of methods available for bulk
   operations.
