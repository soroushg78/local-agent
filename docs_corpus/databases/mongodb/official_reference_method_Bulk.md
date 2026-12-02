=======================

# Bulk() (mongosh method)

> **Note:** 

   MongoDB also provides the `Mongo.bulkWrite()` method for 
   performing bulk write operations.

## Description

.. method:: Bulk()

   Bulk operations builder used to construct a list of write operations
   to perform in bulk for a single collection. To instantiate the
   builder, use either the
   `db.collection.initializeOrderedBulkOp()` or the
   `db.collection.initializeUnorderedBulkOp()` method.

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

## Ordered and Unordered Bulk Operations

The builder can construct the list of operations as *ordered* or
*unordered*.

### Ordered Operations

With an *ordered* operations list, MongoDB executes the write
operations in the list serially. If an error occurs during the
processing of one of the write operations, MongoDB will return without
processing any remaining write operations in the list.

Use `db.collection.initializeOrderedBulkOp()` to create a
builder for an ordered list of write commands.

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

With an *unordered* operations list, MongoDB can execute in parallel,
as well as in a nondeterministic order, the write operations in the
list. If an error occurs during the processing of one of the write
operations, MongoDB will continue to process remaining write operations
in the list.

Use `db.collection.initializeUnorderedBulkOp()` to create a
builder for an unordered list of write commands.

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
 
.. _bulk-methods:

## Methods

The `Bulk()` builder has the following methods:
