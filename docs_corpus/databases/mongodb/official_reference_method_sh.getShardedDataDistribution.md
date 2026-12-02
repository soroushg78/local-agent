================================================

# sh.getShardedDataDistribution() (mongosh method)

## Definition

.. method:: sh.getShardedDataDistribution()

.. versionadded:: 6.0.3

Returns data distribution information for sharded collections.
``sh.getShardedDataDistribution()`` is a shell helper method for the
`$shardedDataDistribution` aggregation pipeline stage.

You can only run the method from a `~bin.mongosh` session
connected to a `~bin.mongos` instance.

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

The method has the following syntax:

```javascript
sh.getShardedDataDistribution()
```

## Example

The following example runs the method:

```javascript
sh.getShardedDataDistribution()
```

The method returns an array of documents for each sharded collection.
For example:

```javascript
[
   {
      ns: 'config.system.sessions',
      shards: [
         {
            shardName: 'shard1',
            numOrphanedDocs: 0,
            numOwnedDocuments: 18,
            ownedSizeBytes: 1782,
            orphanedSizeBytes: 0
         }
      ]
   },
   {
      ns: 'records.people',
      shards: [
         {
            shardName: 'shard1',
            numOrphanedDocs: 0,
            numOwnedDocuments: 21,
            ownedSizeBytes: 134,
            orphanedSizeBytes: 0
         }
      ]
   }
]
```

The following table describes the output fields:

## Learn More

- `$shardedDataDistribution`
- `sh.enableSharding()`
- `sh.addShard()`
- `sh.shardCollection()`
- `sh.reshardCollection()`
