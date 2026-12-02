.. _defragment-sharded-collections:

# Defragment Sharded Collections

Fragmentation is where a sharded collection's data is broken up into an
unnecessarily large number of small chunks. This can increase operation
times of CRUD operations run on that collection. Defragmentation reduces
the number of chunks by merging smaller chunks into larger ones,
resulting in lower CRUD operation times.

If CRUD operation times are acceptable, you don't need to defragment
collections.

The following table summarizes defragmentation information for various
MongoDB versions.

To defragment a sharded collection, use the
`configureCollectionBalancing` command's
``defragmentCollection`` option. The option is available starting in
MongoDB 6.0.

## Before you Begin

Consider these issues before you defragment collections:

- Defragmentation might cause many metadata updates on the shards. If
  your CRUD operations are already taking longer than usual during
  migrations, you should only run defragmentation during a :ref:`shard
  balancing window <sharding-schedule-balancing-window>` to reduce the
  system workload.
- If defragmentation is impacting workload and CRUD latency on the
  cluster, you can reduce the impact using the
  :parameter:`chunkDefragmentationThrottlingMS` parameter.
- Merged chunks lose their placement history.

  - This means that while defragmentation is running, snapshot reads and
    indirectly, transactions, could fail with stale chunk history
    errors.
  - Placement history records the shards that a chunk was stored on.
    Defragmentation erases the placement history and some operations
    could fail, but will typically resolve after around five minutes.

- Defragmentation affects the locality of the documents in a collection
  by moving data between shards. If a collection has ranges of data that
  are frequently accessed, after defragmenting the collection it is
  possible that the frequently accessed data will be on one shard. This
  might decrease the performance of CRUD operations by placing the
  workload on one shard instead of multiple shards.

## Tasks

- :ref:`Manually start defragmenting a sharded collection
  <start-defragmenting-sharded-collection>`
- :ref:`Monitor defragmentation of a sharded collection
  <monitor-defragmentation-sharded-collection>`
- :ref:`Manually stop defragmenting a sharded collection
  <stop-defragmenting-sharded-collection>`

> **Note:** 

   Typically, you should use a :ref:`shard balancing window
   <sharding-schedule-balancing-window>` to specify when the balancer
   runs instead of manually starting and stopping defragmentation.

## Details

This section describes additional details related to defragmenting
sharded collections.

### Configure Collection Balancing Status

The ``defragmentCollection`` field returned by the
`configureCollectionBalancing` command is only ``true`` when
defragmentation is running.

After defragmentation automatically ends or you manually stop
defragmentation, the ``defragmentCollection`` field is removed from the
returned document.

### Operations

Secondary node reads are permitted during defragmentation, but might
take longer to complete until metadata updates on the primary node are
replicated to the secondary nodes.

### Chunk Size, Balancing, and Defragmentation

For details about the MongoDB balancer, see `sharding-balancing`.

For an introduction to ``chunkSize``, see
`tutorial-modifying-chunk-size`.

When the collection data shared between two shards differs by
three or more times the configured ``chunkSize`` setting, the
balancer migrates chunks between the shards.

For example, if ``chunkSize`` is 128 MB and the collection data
differs by 384 MB or more, the balancer migrates chunks between
the shards.

When chunks are moved, split, or merged, the shard metadata is updated
after the chunk operation is committed by a :ref:`config server
<sharding-config-server>`. Shards not involved in the chunk operation
are also updated with new metadata.

The time for the shard metadata update is proportional to the size of
the routing table. CRUD operations on the collection are temporarily
blocked while the shard metadata is updated, and a smaller routing table
means shorter CRUD operation delays.

Defragmenting a collection reduces the number of chunks and the time to
update the chunk metadata.

To reduce the system workload, configure the balancer to run only at a
specific time using a :ref:`shard balancing window
<sharding-schedule-balancing-window>`. Defragmentation runs during the
balancing window time period.

You can use the :parameter:`chunkDefragmentationThrottlingMS` parameter
to limit the rate of split and merge commands run by the balancer.

You can start and stop defragmentation at any time.

You can also set a `shard zone`. A shard zone is
based on the shard key, and you can associate each zone with one or more
shards in a cluster.

A sharded cluster only splits chunks when chunks must be migrated. This 
means the chunk size may exceed ``chunkSize``. Larger chunks reduce the 
number of chunks on a shard and improve performance because the time to 
update the shard metadata is reduced. For example, you might see a 1 TB
chunk on a shard even though you have set ``chunkSize`` to 256 MB.

``chunkSize`` affects the following:

- Maximum amount of data the balancer attempts to migrate between two
  shards in a single chunk migration operation.
- Amount of data migrated during defragmentation.

## Learn More

- Introduction to sharding, see `sharding-introduction`
- Partition data with chunks, see `sharding-data-partitioning`
- Configure collection balancing, see
  `configureCollectionBalancing`
- Examine balancer collection status, see
  `balancerCollectionStatus`
- Configure shard balancing windows, see
  `sharding-schedule-balancing-window`
- Monitor shards using MongoDB Atlas, see `Review Sharded Clusters
  <https://www.mongodb.com/docs/atlas/review-sharded-cluster-metrics/#review-sharded-clusters/>`__

.. toctree::
   :titlesonly:

   Start </core/defragment-sharded-collections/start-defragmenting-sharded-collection>
   Monitor </core/defragment-sharded-collections/monitor-defragmentation-sharded-collection>
   Stop </core/defragment-sharded-collections/stop-defragmenting-sharded-collection>
