.. _read-operations-architecture:

# Distributed Queries in Replica Sets and Sharded Clusters

Learn how MongoDB handles read and write operations in replica sets and
sharded clusters. This page explains the importance of cluster
architecture on query routing and data consistency.

## Read Operations to Replica Sets

By default, clients read from a replica set's :term:`primary`. However,
you can specify a `read preference` to direct
read operations to other members. For example, configure read preferences
to read from secondaries or from the nearest member to:

- Reduce latency in deployments with multiple data centers.
- Perform backup operations.
- Allow reads until a `new primary is elected`.

Read operations from secondary members of replica sets may not reflect
the current state of the primary. Read preferences that direct read
operations to different servers may result in non-monotonic reads.

Clients can use `causally consistent`
sessions, which provides various guarantees including monotonic reads.

You can configure the read preference on a per-connection or
per-operation basis. For more information on read preference or on the
read preference modes, see `read-preference` and
`replica-set-read-preference-modes`.

.. _write-operations-replica-sets:

## Write Operations on Replica Sets

In :term:`replica sets <replica set>`, all write operations go to the
set's :term:`primary`. The primary applies the write operation and
records the operations on the primary's operation log or :term:`oplog`.
The oplog is a reproducible sequence of operations to the data set.
:term:`secondary` members of the set continuously replicate the oplog
and apply the operations to themselves in an asynchronous process.

For more information on replica sets and write operations, see
`replication` and
`write-concern-operation`.

.. _read-operations-sharded-clusters:

## Read Operations to Sharded Clusters

:term:`Sharded clusters <sharded cluster>` allow you to partition a data
set among a cluster of `~bin.mongod` instances in a way that is
nearly transparent to the application. For an overview of sharded
clusters, see the `sharding` section of this manual.

For a sharded cluster, applications issue operations to one of the
`~bin.mongos` instances associated with the cluster.

Read operations on sharded clusters are most efficient when directed to
a specific shard. Queries to sharded collections should include the
collection's `shard key`. When a query
includes a shard key, the `~bin.mongos` can use cluster metadata
from the `config database` to route the
queries to shards.

If a query does not include the shard key, the `~bin.mongos` must
direct the query to *all* shards in the cluster. These *scatter
gather* queries can be inefficient. On larger clusters, scatter gather
queries are unfeasible for routine operations.

For replica set shards, read operations from secondary members of
replica sets may not reflect the current state of the primary. Read
preferences that direct read operations to different servers may result
in non-monotonic reads.

> **Note:** 
   
   - Clients can use `causally consistent`
     sessions, which provides various guarantees, including monotonic
     reads.

   - All members of a shard replica set, not just the primary, maintain
     the metadata regarding chunk metadata. This prevents reads from
     the secondaries from returning :term:`orphaned data <orphaned
     document>` if not using read concern :readconcern:`"available"`.
     In earlier versions, reads from secondaries, regardless of the
     read concern, could return orphaned documents.

For more information on read operations in sharded clusters, see the
`sharded-cluster-query-routing` and `sharding-shard-key`
sections.

.. _write-operations-sharded-clusters:

## Write Operations on Sharded Clusters

For sharded collections in a :term:`sharded cluster`, the
`~bin.mongos` directs write operations from applications to the
shards that are responsible for the specific *portion* of the data
set. The `~bin.mongos` uses the cluster metadata from the
`config database` to route the write
operation to the appropriate shards.

MongoDB partitions data in a sharded collection into *ranges* based on
the values of the :term:`shard key`. Then, MongoDB distributes these
chunks to shards. The shard key determines the distribution of chunks to
shards. This can affect the performance of write operations in the
cluster.

> **Note:** Update operations that affect a *single* document
   **must** include the :term:`shard key` or the ``_id``
   field. Updates that affect multiple documents are more efficient in
   some situations if they have the :term:`shard key`, but can be
   broadcast to all shards.

If the value of the shard key increases or decreases with every
insert, all insert operations target a single shard. As a result, the
capacity of a single shard becomes the limit for the insert capacity
of the sharded cluster.

For more information, see `sharding` and
`bulk-write-operations`.

.. seealso::

   `retryable-writes`

## Change Streams and Orphan Documents

Starting in MongoDB 5.3, during :ref:`range migration
<range-migration-procedure>`, `change stream`
events are not generated for updates to :term:`orphaned documents
<orphaned document>`.

.. _read-operations-connection-pooling:
