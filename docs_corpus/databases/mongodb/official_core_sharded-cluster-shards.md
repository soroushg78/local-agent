.. _shards-concepts:

# Shards

A :term:`shard` contains a subset of sharded data for a :term:`sharded
cluster`. Together, the cluster's shards hold the entire data set for the
cluster.

Shards must be deployed as a :term:`replica set` to provide redundancy and high
availability.

> **Note:** 

   Sharded clusters use the write concern ``"majority"`` for a lot of internal
   operations. Using an arbiter in a sharded cluster is discouraged due to
   `replica-set-arbiter-performance-psa`.

> **Note:** 

   **Typically, do not perform operations directly on a shard because
   they might cause data corruption or data loss.** Users, clients, or
   applications should only directly connect to a shard to perform local
   administrative or maintenance operations.

Performing queries on a single shard only returns a subset of data. Connect to
the `~bin.mongos` to perform cluster level operations, including read or
write operations.

> **Note:** 

   MongoDB does not guarantee that any two contiguous :term:`chunks<chunk>`
   reside on a single shard.

.. _primary-shard:

## Primary Shard

Each database in a sharded cluster has a primary shard. It is the 
default shard for all unsharded collections in the database.
All unsharded collections for a database are created on the database 
primary shard by default. Starting in MongoDB 8.0, you can move 
unsharded collections to another shard using 
`moveCollection`. The primary shard has no relation to the 
primary in a replica set.

The `~bin.mongos` selects the primary shard when creating a new database
by picking the shard in the cluster that has the least amount of data.
`~bin.mongos` uses the ``totalSize`` field returned by the
`listDatabases` command as a part of the selection criteria.

To change the primary shard for a database, use the `movePrimary`
command. The process of migrating the primary shard may take significant time
to complete, and you should not access the collections associated to the
database until it completes. Depending on the amount of data being migrated,
the migration may affect overall cluster operations. Consider the impact to
cluster operations and network load before attempting to change the primary
shard.

When you deploy a new :term:`sharded cluster` with shards that were
previously used as replica sets, all existing databases
continue to reside on their original replica sets. Databases created
subsequently may reside on any shard in the cluster.

## Shard Status

Use the `sh.status()` method in `~bin.mongosh` to
see an overview of the cluster. This reports includes which shard is
primary for the database and the :term:`chunk` distribution across the
shards. See `sh.status()` method for more details.

## Sharded Cluster Security

Use `/core/security-internal-authentication` to enforce intra-cluster
security and prevent unauthorized cluster components from accessing the
cluster. You must start each `~bin.mongod` in the cluster with the
appropriate security settings in order to enforce internal authentication.

Starting in MongoDB 5.3, `SCRAM-SHA-1`
cannot be used for intra-cluster authentication. Only
`SCRAM-SHA-256` is supported.

In previous MongoDB versions, SCRAM-SHA-1 and SCRAM-SHA-256 can both be
used for intra-cluster authentication, even if SCRAM is not explicitly
enabled.

See `/tutorial/deploy-sharded-cluster-with-keyfile-access-control` for a
tutorial on deploying a secured sharded cluster.

### Shard Local Users

Each shard supports `/core/authorization` *(RBAC)* for restricting
unauthorized access to shard data and operations. Start each `~bin.mongod`
in the replica set with the :option:`--auth <mongod --auth>` option to enforce RBAC.
Alternatively, enforcing `/core/security-internal-authentication` for
intra-cluster security also enables user access controls via RBAC.

Starting in MongoDB 5.3, `SCRAM-SHA-1`
cannot be used for intra-cluster authentication. Only
`SCRAM-SHA-256` is supported.

In previous MongoDB versions, SCRAM-SHA-1 and SCRAM-SHA-256 can both be
used for intra-cluster authentication, even if SCRAM is not explicitly
enabled.

Each shard has its own shard-local users. These users cannot be used
on other shards, nor can they be used for connecting to the cluster
via a `~bin.mongos`.

See `/tutorial/enable-authentication` for a tutorial on enabling
adding users to an RBAC-enabled MongoDB deployment.
