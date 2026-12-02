===============================

# db.currentOp() (mongosh method)

## Definition

.. method:: db.currentOp()

   .. |command| replace:: db.currentOp()
   
   .. |operation| replace:: `db.currentOp()`

   .. important:: 
   
      .. include:: /includes/fact-currentOp-aggregation-stage.rst

   Returns a :term:`document` that contains information on in-progress
   operations for the database instance. The `db.currentOp()`
   method wraps the database command `currentOp`. 

   .. note::

      .. include:: /includes/5.0-fact-currentop.rst

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

### Syntax

`db.currentOp()` has the following form:

```javascript
db.currentOp(<operations>)
```

`db.currentOp()` can take the following *optional*
argument:

.. _currentOp-behavior:

## Behavior

`db.currentOp()` can accept a filter document or a boolean
parameter.

If you pass a filter document to `db.currentOp()`, the output
returns information only for the current operations that match the
filter. The filter document can contain:

 
Passing in ``true`` to `db.currentOp()` is equivalent to
passing in a document of ``{ "$all": true }``. The following operations
are equivalent:

```javascript
db.currentOp(true)
db.currentOp( { "$all": true } )
```

`db.currentOp` and the
`database profiler` report the same
basic diagnostic information for all CRUD operations, including the
following:

- `aggregate`
- `count`
- `delete`
- `distinct`
- ``find`` (`OP_QUERY` and
  `command`)
- `findAndModify`
- ``getMore`` (`OP_GET_MORE` and
  `command`)
- `insert`
- `mapReduce`
- `update`

These operations are also included in the logging of
slow queries. See :setting:`~operationProfiling.slowOpThresholdMs` for
more information about slow query logging.

## Access Control

On systems running with :setting:`~security.authorization`, the user
must have access that includes the :authaction:`inprog` privilege
action. 

Users can run ``db.currentOp( { "$ownOps": true }
)`` on `~bin.mongod` instances to view their own operations
even without the :authaction:`inprog` privilege action.

.. seealso::

   `create-role-to-manage-ops`

.. _currentOp-method-examples:

## Examples

The following examples use the `db.currentOp()` method with
various query documents to filter the output.

.. NOTE TO WRITERS: If you're editing the following examples, make
   sure that you also update the examples on currentOp (the equiv. 
   command). Single sourcing is weird due to diffs in code block. - ARM

### Write Operations Waiting for a Lock

The following example returns information on all write operations that
are waiting for a lock:

```javascript
db.currentOp(
   {
     "waitingForLock" : true,
     $or: [
        { "op" : { "$in" : [ "insert", "update", "remove" ] } },
        { "command.findandmodify": { $exists: true } }
    ]  
   }
)
```

### Active Operations with no Yields

The following example returns information on all active running
operations that have never yielded:

```javascript
db.currentOp(
   {
     "active" : true,
     "numYields" : 0,
     "waitingForLock" : false
   }
)
```

### Active Operations on a Specific Database

The following example returns information on all active operations for
database ``db1`` that have been running longer than 3 seconds:

```javascript
db.currentOp(
   {
     "active" : true,
     "secs_running" : { "$gt" : 3 },
     "ns" : /^db1\./
   }
)
```

.. _currentOp-index-creation:

### Active Indexing Operations

The following example returns information on index creation operations
on any number of fields:

```javascript
db.getSiblingDB("admin").aggregate( [
   { $currentOp : { idleConnections: true } },
   { $match: {
         $or: [
            { "op": "command", "command.createIndexes": { $exists: true } },
            { "op": "none", "msg": /^Index Build/ }
         ]
      }
   }
] )
```

> **Note:** 
   
   Active Indexing Operations do not apply to `rolling index builds`. 

## Output Example

The following is a prototype of `db.currentOp()` output.

.. _db.currentOp-specific-output-examples:

## Specific Output Examples

These output samples illustrate ``currentOp`` output for particular
operations. The fields that make up the actual output vary depending on
the server's role. 

.. _db.currentOp-resharding-ex:

### Resharding Output Example

```javascript
{
    shard: '<string>',
    totalCopyTimeElapsedSecs: Long('<count>'),
    totalApplyTimeElapsedSecs: Long('<count>'),
    totalCriticalSectionTimeElapsedSecs: Long('<count>'),
    totalIndexBuildTimeElapsedSecs: Long('<count>'),
    indexesToBuild: Long('<count>'),
    indexesBuilt: Long('<count>'),
    oplogEntriesFetched: Long('<count>'),
    oplogEntriesApplied: Long('<count>'),
    insertsApplied: Long('<count>'),
    updatesApplied: Long('<count>'),
    deletesApplied: Long('<count>'),
    type: 'op',
    desc: 'ReshardingMetrics{Donor|Recipient|Coordinator}Service <reshardingUUID>',
    op: 'command',
    ns: '<database>.<collection>',
    originatingCommand: {
       reshardCollection: '<database>.<collection>',
       key: '<shardkey>',
       unique:'<boolean>',
       collation: { locale: 'simple' }
    },
    totalOperationTimeElapsedSecs: Long('<count>'),
    recipientState: '<service state>',
    remainingOperationTimeEstimatedSecs: Long('<count>'),
    approxDocumentsToCopy: Long('<count>'),
    approxBytesToCopy: Long('<count>'),
    bytesCopied: Long('<count>'),
    countWritesToStashCollections: Long('<count>'),
    documentsCopied: Long('<count>'),
    provenance: 'reshardCollection'
}
```

.. _db.currentOp-output-fields:

## Output Fields

For a complete list of `db.currentOp()` output fields, see
`currentOp`.
