===============================================

# sh.getTransitionToDedicatedConfigServerStatus()

## Definition

.. method:: sh.getTransitionToDedicatedConfigServerStatus()

   .. include:: /includes/command/getTransitionToDedicatedConfigServerStatus.rst

   .. versionadded:: 9.0

   .. |dbcommand| replace:: `getTransitionToDedicatedConfigServerStatus` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

## Compatibility

This method is available in deployments hosted in the following
environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

```javascript
sh.getTransitionToDedicatedConfigServerStatus()
```

### Output Fields

For output fields, see the :ref:`getTransitionToDedicatedConfigServerStatus
<manual-getTransitionToDedicatedConfigServerStatus-output>` command.

## Behavior

### Access Requirements

If you have :setting:`~security.authorization` enabled, you must
have the :authrole:`clusterManager` role or any role that
includes the :authaction:`removeShard` action.

### Database Migration Requirements

If the embedded config server is also the primary of one of the cluster's 
databases, then you must manually move the databases to a new shard after 
migrating all data from the shard. See the `movePrimary` command and
the `remove-shards-from-cluster-tutorial` for more information.

### Collection Migration Requirements

If one of the unsharded collections is on the embedded config server, you must 
first migrate the collection to a different shard.

To migrate an unsharded collection, see the
`moveCollection` command.

## Example

The following example returns the draining status of the config shard
during a transition to a dedicated config server:

```javascript
.. input::
   :language: javascript

   sh.getTransitionToDedicatedConfigServerStatus()

.. output::
   :language: javascript

   {
      "state" : "ongoing",
      "remaining" : {
         "chunks" : NumberLong(2),
         "collectionsToMove" : NumberLong(1),
         "dbs" : NumberLong(1),
        "jumboChunks" : NumberLong(0),
         "estimatedRemainingBytes" : NumberLong(18)
      },
      "msg" : "draining ongoing",
      "dbsToMove" : [
         "testDB"
      ],
      "note" : "you need to call moveCollection for collectionsToMove and afterwards movePrimary for the dbsToMove",
      "collectionsToMove" : [
         "testDB.testCollUnsharded"
      ],
      "ok" : 1,
      "$clusterTime" : {
         "clusterTime" : Timestamp(1772210444, 27),
         "signature" : {
            "hash" : BinData(0,"AAAAAAAAAAAAAAAAAAAAAAAAAAA="),
            "keyId" : NumberLong(0)
         }
      },
      "operationTime" : Timestamp(1772210444, 27)
   }
```

## Learn More

- `sh.shardDrainingStatus`
- `getTransitionToDedicatedConfigServerStatus`
- `startTransitionToDedicatedConfigServer`
- `stopTransitionToDedicatedConfigServer`
- `commitTransitionToDedicatedConfigServer`
