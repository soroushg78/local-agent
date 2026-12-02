# sh.unshardCollection (mongosh method)

## Definition

.. method:: sh.unshardCollection( namespace, shardID )

   .. include:: /includes/method/sh.unshardCollection

   .. |dbcommand| replace:: `unshardCollection` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   The ``sh.unshardCollection`` method requires you to specify the shard
   to receive the collection data. With the `unshardCollection`
   command, if you don't specify the destination shard, the cluster automatically
   selects the shard with the least data.

   If the collection uses `zone sharding`,
   you must first remove the range associations and shard from
   the zone before you unshard the collection. For more
   information, see `sh-unshard-remove-zone-ranges`.

   .. include:: /includes/fact-unshardCollection-oplog

## Syntax

``sh.unshardCollection`` has the following syntax:

```text
sh.unshardCollection( namespace, shardID )
```

### Parameters

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments:

.. |uc| replace:: ``sh.unshardCollection()``

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

## Considerations

- |uc| can only be run on sharded clusters.
- |uc| can only operate on sharded collections.
- Only one |uc| operation can run at a time. You cannot run concurrent
  |uc| operations.
- .. include:: /includes/fact-resharding-concurrency.rst
- |uc| has a 5 minute minimum duration.
- You must rebuild {+fts+} indexes after |uc| runs.
- :rsconf:`writeConcernMajorityJournalDefault` must be ``true``.
- You cannot make topology changes, such as adding or removing shards
  or transitioning between embedded and dedicated config servers, until
  |uc| completes.
- You cannot run the following operations on the collection that
  is being unsharded while |uc| is in progress:

  - `collMod`
  - `convertToCapped`
  - `createIndexes`
  - `db.collection.createIndexes()`
  - `drop`
  - `db.collection.drop()`
  - `dropIndexes`
  - `db.collection.dropIndex()`
  - `renameCollection`
  - `db.collection.renameCollection()`

- You cannot run the following operations on the cluster while
  ``unshardCollection`` is in progress:

  - `addShard`
  - `removeShard`
  - `db.createCollection()`
  - `dropDatabase`
  - `transitionToDedicatedConfigServer`
  - `transitionFromDedicatedConfigServer`

- Index builds that occur while |uc| is in progress might silently fail.

  - Do not create indexes while |uc| is in progress.

  - Do not call |uc| if there are ongoing index builds.

- To avoid error, MongoDB automatically drops the zones in your collection 
  when you run ``unshardCollection``. 
- If the collection you're unsharding uses :atlas:`{+fts+}
  </atlas-search>`, the search index becomes unavailable when the
  unsharding operation completes. You need to manually rebuild the
  search index once the unsharding operation completes.
- If the collection you're unsharding is archived in :ref:`Atlas Online 
  Archives <manage-online-archive>`, the online archive files are marked as 
  ``Orphaned`` once the unsharding operation completes. You can
  :atlas:`create </online-archive/configure-online-archive/>` another
  online archive for the same
  database, collection, and fields as the orphaned archive as long as 
  there is no other archive for that same combination in the ``Active`` state.

## Requirements

## Behavior

.. _sh-unshard-remove-zone-ranges:

### Unshard Zones

## Examples

### Unshard a Collection

This example unshards a collection named ``inventory`` on the
``app`` database to the ``shard02`` shard.

```javascript
sh.unshardCollection( "app.inventory", "shard02" )
```

To get a list of the available shard IDs, run `sh.status()`.
For details, see `sh.status() Output`.

.. _unshard-method-zones:

## Learn More

- `unshardCollection`
- `unshard-collection-task`
