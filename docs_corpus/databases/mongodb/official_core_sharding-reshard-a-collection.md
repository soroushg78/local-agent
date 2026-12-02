.. _sharding-resharding:

# Reshard a Collection

The ideal shard key allows MongoDB to distribute documents evenly
throughout the cluster while facilitating common query patterns. A
suboptimal shard key can lead to performance or scaling issues due to
uneven data distribution. You can change the shard key for a collection to
change the distribution of your data across a cluster.

Starting in MongoDB 8.0, you can reshard a collection on the same shard key,
allowing you to redistribute data to include new shards or to different zones
without changing your shard key. To reshard to the same shard key, set
`forceRedistribution` to ``true``.

Starting in MongoDB 8.0.10, you can reshard a time series collection. All
shards in the time series collection must run version 8.0.10 or later to
reshard. 

> **Note:** 

   Before resharding your collection, read
   `shardkey-troubleshoot-shard-keys` for information on common
   performance and scaling issues and advice on how to fix them.

.. _resharding-limitations:

## About this Task

- Only one collection can be resharded at a time.

- :rsconf:`writeConcernMajorityJournalDefault` must be ``true``.

- To reshard a collection that has a :ref:`uniqueness
  <index-type-unique>` constraint, the new shard key must satisfy
  the `unique index requirements` for 
  any existing unique indexes.

- The following commands and corresponding shell methods are not
  supported on the collection that is being resharded while the
  resharding operation is in progress:

  - `collMod`
  - `convertToCapped`
  - `createIndexes`
  - `~db.collection.createIndex()`
  - `drop`
  - `~db.collection.drop()`
  - `dropIndexes`
  - `~db.collection.dropIndex()`
  - `renameCollection`
  - `~db.collection.renameCollection()`

- If you run one of the following operations, the operation waits until
  resharding completes before executing:

  - `addShard`
  - `removeShard`
  - `dropDatabase` on the database hosting the collection undergoing resharding

- If the collection you're resharding uses :atlas:`{+fts+}
  </atlas-search>`, the search index becomes unavailable when the
  resharding operation completes. You need to manually rebuild the
  search index once the resharding operation completes.

- If the collection you're resharding is archived in :ref:`Atlas Online 
  Archives <manage-online-archive>`, the online archive files are marked as 
  ``Orphaned`` once the resharding operation completes. You can
  :atlas:`create </online-archive/configure-online-archive/>` another
  online archive for the same
  database, collection, and fields as the orphaned archive as long as 
  there is no other archive for that same combination in the ``Active`` state.

.. _reshard-requirements:

## Before you Begin

.. |operation| replace:: resharding
.. |op| replace:: reshard

Before you begin |operation| your collection, ensure that you meet the
following requirements:

- .. include:: /includes/resharding-time-reqs.rst

- Your database meets these resource requirements:

  - .. include:: /includes/reshard-storage-space.rst
  - .. include:: /includes/resharding-mc-io.rst
  - .. include:: /includes/resharding-mc-cpu.rst

  .. include:: /includes/resharding-mc-important.rst

- You do not need to create an index on the new shard key before
  resharding. The resharding operation builds the required indexes
  automatically during the index phase.

- No index builds are in progress. To check for running index builds,
  use ``$currentOp``:

  .. code-block:: javascript
     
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

  In the result document, if the ``inprog`` field value is an empty
  array, there are no index builds in progress:

  .. code-block:: javascript
     :copyable: false

     {
        inprog: [],
        ok: 1,
        '$clusterTime': { ... },
        operationTime: <timestamp>
     }

> **Note:** 

    A |operation| operation is a write-intensive process which
    can generate increased rates of oplog. You may wish to:

    - set a fixed oplog size to prevent unbounded oplog growth.
    - increase the oplog size to minimize the chance that one or more
      secondary nodes becomes stale.
    
    See the `replica-set-oplog` documentation for more details.

### Two-Phase Write Protocol

Queries that don't include the full shard key in the query filter may
require a two-phase write protocol. This protocol broadcasts the query
to multiple shards and can significantly reduce performance.

- Queries that provide the old shard key instead of the new shard key
  use the two-phase write protocol.

- The `~db.collection.deleteOne` method uses the two phase write
  protocol when the query filter doesn't use the full shard key or the
  ``_id`` field.

- The `~db.collection.replaceOne` and
  `~db.collection.updateOne` methods:

  - When the query provides the full shard key, the two phase protocol is
    never used.

  - When the query doesn't provide the full shard key but provides the
    ``_id`` field, the use of the two phase write protocol depends on
    the value of ``upsert``. If ``upsert`` is set to ``true``, the two
    phase write protocol is used. If ``upsert`` is ``false``, the two
    phase write protocol is not used.

  - When the query provides neither the full shard key nor the ``_id``
    field, the two phase write protocol is always used.

- The following methods use the two-phase write protocol when the query
  filter doesn't use the full shard key:

  - `~db.collection.findAndModify`
  - `~db.collection.findOneAndDelete`
  - `~db.collection.findOneAndReplace`
  - `~db.collection.findOneAndUpdate`

For optimal performance, update your application after the resharding
operation completes to use the new shard key in query filters for
these operations.

.. _resharding_process:

## Steps

> **Note:** 

   We strongly recommend that you check the
   `resharding-limitations` and read the `resharding_process`
   section in full before resharding your collection.

In a collection resharding operation, a shard can be a:

- **donor**, which currently stores :term:`chunks <chunk>` for the
  sharded collection.
- **recipient**, which stores new chunks for the sharded collection
  based on the :term:`shard keys <shard key>` and :ref:`zones
  <zone-sharding>`.

A shard can be donor and a recipient at the same time.

The config server primary is always the resharding coordinator and
starts each phase of the resharding operation.

## Behavior

### Minimum Duration of a Resharding Operation

The minimum duration of a resharding operation is always 5 minutes.

### Retryable Writes

`Retryable writes` initiated before or during
resharding can be retried during and after the collection has been
resharded for up to 5 minutes. After 5 minutes you may be unable to find
the definitive result of the write and subsequent attempts to retry the
write fail with an ``IncompleteTransactionHistory`` error.

### Reshard Limitations

.. Limitations on resharding/rewriting collections

- .. include:: /includes/fact-resharding-concurrency.rst

- If the collection uses `Atlas Search`, the
  search index becomes unavailable after the operation
  completes. To restore it, manually rebuild the search index.

- Collections that use queryable encryption are not supported.

## Error Case

### Duplicate ``_id`` Values

The resharding operation fails if ``_id`` values are not globally unique
to avoid corrupting collection data. Duplicate ``_id`` values can also
prevent successful chunk migration. If you have documents with duplicate
``_id`` values, copy the data from each into a new document, and then
delete the duplicate documents.
