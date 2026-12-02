==============================================

# sh.balancerCollectionStatus() (mongosh method)

## Definition

.. method:: sh.balancerCollectionStatus(namespace)

   Returns a document that contains information about whether the
   chunks of a sharded collection are balanced (i.e. do not need to be
   moved) as of the time the command is run or need to be moved because
   of draining shards, zone violation or imbalance of chunks across
   shards. 
   
   .. |dbcommand| replace:: `balancerCollectionStatus` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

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

## Syntax

The `sh.balancerCollectionStatus` has the following form:

```javascript
sh.balancerCollectionStatus( <namespace> )
```

### Parameter

The `sh.balancerCollectionStatus()` method takes the following parameter:

## Access Control

When running with access control, the user must have the
:authaction:`enableSharding` privilege actions on :ref:`database
and/or collection <resource-specific-db-and-or-collection>` to run the
method. That is, a user must have a `role` that grants the
following `privilege`:

  { resource: { db: <database>, collection: <collection> }, actions: [ "enableSharding" ] }

The built-in :authrole:`clusterManager` role provides the appropriate
privileges.

## Examples

To check whether the chunks of a sharded collection ``test.contacts``
is currently in balance, connect to a `~bin.mongos` instance
and issue the following:

```javascript
sh.balancerCollectionStatus("test.contacts")
```

If the chunks for the collection do not need to be moved, the method
returns an output similar to the following:

```javascript
{
   "balancerCompliant" : true,
   "ok" : 1,
   "operationTime" : Timestamp(1583193238, 1),
   "$clusterTime" : {
      "clusterTime" : Timestamp(1583193238, 1),
      "signature" : {
         "hash" : BinData(0,"AAAAAAAAAAAAAAAAAAAAAAAAAAA="),
         "keyId" : Long(0)
      }
   }
}
```

.. _balancer-collection-status-defrag-output-method:

### Ongoing Defragmentation Process

.. |balancer-command| replace:: ``sh.balancerCollectionStatus`` method

If the queried namespace is going through chunk defragmentation, the
|balancer-command| returns output similar to the following:

```javascript
{
   "chunkSize": Long("128"),
   "balancerCompliant": false,
   "firstComplianceViolation": "defragmentingChunks",
   "details": {
      "currentPhase": "moveAndMergeChunks",
      "progress": { "remainingChunksToProcess": 1 }
   }
}
```

> **Note:** 
   
   Chunk defragmentation occurs in multiple phases. The ``progress`` field
   only pertains to the current phase. 

For the description of the output, see :ref:`balancerCollectionStatus
Output <cmd-balancer-CollectionStatus-output>`.
