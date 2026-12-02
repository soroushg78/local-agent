.. _task-move-a-collection:

# Move a Collection

.. |mc| replace:: ``moveCollection``

Starting in MongoDB 8.0, you can move an unsharded collection to a 
different shard using the `moveCollection` command. 

## About this Task

- |mc| can only be run on sharded clusters.
- |mc| can only move unsharded collections.
- Only one |mc| operation can run at a time. You cannot run concurrent
  |mc| operations.
- .. include:: /includes/fact-resharding-concurrency.rst
- |mc| has a 5 minute minimum duration.
- :rsconf:`writeConcernMajorityJournalDefault` must be ``true``.
- To move a collection that has a :ref:`uniqueness
  <index-type-unique>` constraint, the new index must satisfy
  the `unique index requirements` for 
  any existing unique indexes.
- If the collection that is being moved uses {+fts+}, its search indexes become
  unavailable after ``moveCollection`` completes. You must manually rebuild
  the search indexes.
- If the collection you're moving is archived in :ref:`Atlas Online 
  Archives <manage-online-archive>`, the online archive files are marked as 
  ``Orphaned`` once the moving operation completes. You can
  :atlas:`create </online-archive/configure-online-archive/>` another
  online archive for the same
  database, collection, and fields as the orphaned archive as long as 
  there is no other archive for that same combination in the ``Active`` state.
- You cannot make topology changes, such as add or remove shard or 
  transition between embedded and dedicated config servers, until
  ``moveCollection`` completes.
- You cannot run the following operations against the collection that 
  is being moved while |mc| is in progress:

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

- You cannot run the following operations against the cluster while
  ``moveCollection`` is in progress:

  - `addShard`
  - `removeShard`
  - `db.createCollection()`
  - `dropDatabase`
  - `transitionToDedicatedConfigServer`
  - `transitionFromDedicatedConfigServer`

- Index builds that occur while |mc| is in progress might silently fail.

  - Do not create indexes while |mc| is in progress.

  - Do not call |mc| if there are ongoing index builds.

## Access Control

If your deployment has `access control` enabled, 
the :authrole:`enableSharding` role grants you access to run the 
``moveCollection`` command.

## Before you Begin

Before you move your collection, ensure that you meet the following 
requirements:

- .. include:: /includes/sharding-mc-time.rst

- Your database meets these resource requirements:

  - .. include:: /includes/mc-space-requirements.rst 
  - .. include:: /includes/resharding-mc-io.rst
  - .. include:: /includes/resharding-mc-cpu.rst

> **Note:** 

   These requirements are not enforced by the database. A failure to
   allocate enough resources can result in:

   - the database running out of space and shutting down
   - decreased performance
   - the operation taking longer than expected

   If your application has time periods with less traffic, perform this
   operation on the collection during that time if possible.

## Steps

.. procedure::
   :style: normal
   
   .. step:: Move the collection.

      To move an unsharded collection named ``inventory`` on the
      ``app`` database to the ``shard02`` shard, run ``moveCollection``:

      .. include:: /includes/mc-code-block.rst

      .. include:: /includes/mc-sh-status.rst

   .. step:: Monitor the progress of the moveCollection operation.

      a. Monitor the time remaining.

         To monitor the time remaining for the ``moveCollection`` 
         operation, use the `$currentOp` pipeline stage. 

         This example shows how to check the progress of 
         ``moveCollection`` on the ``app.inventory`` collection:

         .. code-block:: javascript

            db.getSiblingDB("admin").aggregate( [
               { $currentOp: { allUsers: true, localOps: false } },
               {
                  $match: {
                  type: "op",
                  "originatingCommand.reshardCollection": "app.inventory"
                  }
               }
            ] )

         .. note::

            To see updated values, you need to continuously run the
            preceeding pipeline.

         The `$currentOp` pipeline outputs:

         - ``totalOperationTimeElapsedSecs``: elapsed operation time in
           seconds
         - ``remainingOperationTimeEstimatedSecs``: estimated time 
           remaining in seconds for the current ``moveCollection``
           operation. It is returned as ``-1`` when a new 
           ``moveCollection`` operation starts.

         .. note::

            ``remainingOperationTimeEstimatedSecs`` is set to a pessimistic time
            estimate:

            - The catch-up phase time estimate is set to the clone phase time, which
               is a relatively long time.
            - In practice, if there are only a few pending write operations, the
               actual catch-up phase time is relatively short.

         This pipeline stage has output similar to the following:

         .. code-block:: javascript
            :copyable: false
            :emphasize-lines: 14-15

            [
               {
                  shard: '<shard>',
                  type: 'op',
                  desc: 'ReshardingRecipientService | ReshardingDonorService | ReshardingCoordinatorService <reshardingUUID>',
                  op: 'command',
                  ns: '<database>.<collection>',
                  originatingCommand: {
                  reshardCollection: '<database>.<collection>',
                  key: <shardkey>,
                  unique: <boolean>,
                  collation: { locale: 'simple' }
                  },
                  totalOperationTimeElapsedSecs: <number>,
                  remainingOperationTimeEstimatedSecs: <number>,
                  ...
               },
               ...
            ]

      #. Monitor the number of bytes transferred.

         To monitor the number of bytes transferred,  
         use :serverstatus:`shardingStatistics.resharding.active.bytesCopied`
         and compare against the number of bytes in the collection.

   .. step:: Confirm the collection has been moved.

      To confirm the collection has been moved to the expected shard, 
      use the `$collStats` pipeline stage.

      This example shows how to confirm that the ``app.inventory``
      collection exists on the expected shard:

      .. code-block:: javascript

         db.inventory.aggregate( [ 
           { $collStats: {} }, 
           { $project: { "shard": 1 } } 
         ] )

      This pipeline stage has output similar to the following:

      .. code-block:: javascript
         :copyable: false

         [ { shard: 'shard02' } ]

## Learn More

- `moveable-collections`
- `moveCollection`
- `sh.moveCollection`
