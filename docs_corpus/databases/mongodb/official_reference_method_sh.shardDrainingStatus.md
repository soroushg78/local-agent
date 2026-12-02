=========================================

# sh.shardDrainingStatus() (mongosh method)

## Definition

.. method:: sh.shardDrainingStatus(shardId)

   .. include:: /includes/command/shardDrainingStatus.rst

   .. versionadded:: 9.0

   If you don't specify ``shardId``, the method returns the status of
   all shards that are currently draining.

   .. |dbcommand| replace:: `shardDrainingStatus` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

## Compatibility

This method is available in deployments hosted in the following
environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

> **Note:** 

   .. include:: /includes/edit-shards-atlas-compatibility.rst

## Syntax

```javascript
sh.shardDrainingStatus( <shardId> )
```

### Parameters

### Output Fields

For output fields, see the :ref:`shardDrainingStatus
<manual-shardDrainingStatus-output>` command.

## Behavior

### Access Requirements

If you have :setting:`~security.authorization` enabled, you must
have the :authrole:`clusterManager` role or any role that
includes the :authaction:`removeShard` action.

### Database Migration Requirements

Each database in a sharded cluster has a primary shard. If the
shard you want to drain is also the primary of one of the
cluster's databases, then you must manually move the databases
to a new shard after migrating all data from the shard. See the
`movePrimary` command and the
`remove-shards-from-cluster-tutorial` for more information.

### Collection Migration Requirements

Unsharded collections are stored on individual shards. If one of
these collections is on the shard you want to remove, you must
first migrate the collection to a different shard.

To migrate an unsharded collection, see the
`moveCollection` command.

## Example

The following example returns the draining status of the ``shard04``
shard:

```javascript
.. input::
   :language: javascript

   sh.shardDrainingStatus( "shard04" )

.. output::
   :language: javascript

   {
      msg: "draining ongoing",
      state: "ongoing",
      remaining: {
         chunks: Long(2),
         dbs: Long(2),
         jumboChunks: Long(0),
         collectionsToMove: Long(2)
      },
      shard: "shard04",
      note: "you need to call moveCollection for collectionsToMove and afterwards movePrimary for the dbsToMove",
      dbsToMove: [
         "fizz",
         "buzz"
      ],
      collectionsToMove: [
         "fizz.coll1",
         "buzz.coll1"
      ],
      ok: 1,
      operationTime: Timestamp(1575399086, 1655),
      $clusterTime: {
         clusterTime: Timestamp(1575399086, 1655),
         signature: {
            hash: BinData(0,"XBrTmjMMe82fUtVLRm13GBVtRE8="),
            keyId: Long("6766255701040824328")
         }
      }
   }
```

## Learn More

- `sh.getTransitionToDedicatedConfigServerStatus`
- `shardDrainingStatus`
- `startShardDraining`
- `stopShardDraining`
- `commitShardRemoval`
