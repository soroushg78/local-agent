.. _unshard-collection-task:

# Unshard a Collection

You can unshard a sharded collection with the
`unshardCollection` command. When you unshard a collection,
the collection cannot be partitioned across multiple :term:`shards
<shard>` and the :term:`shard key` is removed.

By default, when you unshard a collection, MongoDB moves the
collection's data to the shard with the least amount of data.
Alternatively, you can specify which shard to place the data on. 

## About this Task

### Compatibility

You can perform this task on deployments hosted in the following
environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This task is not available on the {+atlas+} Free or Flex Tiers.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

### Restrictions

.. |uc| replace:: ``unshardCollection``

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

## Access Control

If your deployment has `access control` enabled, 
the :authrole:`enableSharding` role grants you access to run the 
``unshardCollection`` command.

## Before you Begin

Before you unshard your collection, ensure that you meet the following
requirements:

- .. include:: /includes/sharding-mc-time.rst

- Your database meets these resource requirements:

  - .. include:: /includes/mc-space-requirements.rst
  - .. include:: /includes/resharding-mc-io.rst
  - .. include:: /includes/resharding-mc-cpu.rst

## Steps

.. procedure::
   :style: normal

   .. step:: (Optional) List shard names

      If you want to put the data from your sharded collection on a
      specific shard, you need the target shard's name.

      To see the list of shard names in your cluster, use the
      `listShards` command:

      .. code-block:: javascript

         db.adminCommand( { listShards: 1 } )

      The ``shards._id`` field lists the name of each shard.
   
   .. step:: Unshard the collection

      To unshard a collection, run the `unshardCollection` command.
      The following example unshards a collection called ``us_accounts`` in
      the ``sales`` database:

      .. code-block:: javascript

         db.adminCommand( {
            unshardCollection: "sales.us_accounts",
            toShard: "shard1"
         } )

      After the unshard operation completes, the data in the
      ``us_accounts`` collection is on ``shard1``. If you omit the
      ``toShard`` field, the data is placed on the shard with the least
      amount of data.

   .. step:: Confirm that the collection is unsharded

      To confirm that the collection is unsharded, use the
      `$shardedDataDistribution` stage and try to match on the
      unsharded namespace:
      
      .. code-block:: javascript

         db.aggregate( [
            { $shardedDataDistribution: { } }, 
            { $match: {  "ns": "sales.us_accounts" } }
         ] )

      If the aggregation doesn't return any data, the collection is
      unsharded.

## Learn More

- `sh.abortUnshardCollection()`
- `remove-shards-from-cluster-tutorial`
- `shard-key-refine`
