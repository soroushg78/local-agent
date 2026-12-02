.. _stop-unshard-collection-task:

# Stop Unsharding a Collection

You can stop unsharding a sharded collection with the
`abortUnshardCollection` command. 

## About this Task

To stop an in-progress ``unshardCollection`` operation, run the 
``abortUnshardCollection`` command.

.. |operation| replace:: unsharding

> **Note:** 

    A |operation| operation is a write-intensive process which
    can generate increased rates of oplog. You may wish to:

    - set a fixed oplog size to prevent unbounded oplog growth.
    - increase the oplog size to minimize the chance that one or more
      secondary nodes becomes stale.
    
    See the `replica-set-oplog` documentation for more details.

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

.. |uc| replace:: ``abortUnshardCollection``

- |uc| can only be run on sharded clusters.
- |uc| can only operate on sharded collections.
- |uc| can only operate on a single collection at a time.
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

## Access Control

If your deployment has `access control` enabled, 
the :authrole:`enableSharding` role grants you access to run the 
``abortUnshardCollection`` command.

## Steps

.. procedure::
   :style: normal

   .. step:: Stop unsharding the collection

      To stop unshard a collection, run the `abortUnshardCollection` command.
      The following example stops ``unshardCollection`` operations on the ``us_accounts`` 
      in the ``sales`` database:

      .. code-block:: javascript

         db.adminCommand( {
            abortUnshardCollection: "sales.us_accounts",
         } )

   .. step:: Confirm the unsharding operation has been stopped

      To confirm the ``unshardCollection`` operation has been stopped,
      use the `sh.status()` method:
  
      .. code-block:: javascript

         sh.status()

      This sample output shows the collection as sharded with its 
      `original shard key`:

      .. code-block:: javascript
         :copyable: false
         :emphasize-lines: 3

         collections: {
            'sales.us_accounts': {
               shardKey: { account_number: 1 },
               unique: false,
               balancing: true,
               chunkMetadata: [
                 { shard: 'shard-0', nChunks: 1 },
                 { shard: 'shard-1', nChunks: 1 }
               ],
               chunks: [
                 { min: { _id: MinKey() }, max: { _id: Long('0') }, 'on shard': 'shard-0', 'last modified': Timestamp({ t: 1, i: 0 }) },
                 { min: { _id: Long('0') }, max: { _id: MaxKey() }, 'on shard': 'shard-1', 'last modified': Timestamp({ t: 1, i: 1 }) }
               ], 
               ... }
             ... }
 

## Learn More

- `abortUnshardCollection`
- `sh.abortUnshardCollection()`
- `unshard-collection-task`
