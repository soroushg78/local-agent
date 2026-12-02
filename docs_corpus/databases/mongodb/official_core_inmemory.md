.. _storage-inmemory:

# In-Memory Storage Engine for Self-Managed Deployments

The in-memory storage engine is included in MongoDB Enterprise. It is not 
available for MongoDB Community Edition.

Other than some metadata and diagnostic data, the in-memory storage engine does
not maintain any on-disk data, including configuration data, indexes, user
credentials, etc. By avoiding disk I/O, the in-memory storage engine allows for
more predictable latency of database operations.

.. _inmemory-specify-storage-engine:

## Specify In-Memory Storage Engine

To select the in-memory storage engine, specify:

- ``inMemory`` for the :option:`--storageEngine <mongod --storageEngine>` option, or the
  :setting:`storage.engine` setting if using a configuration file.

- ``--dbpath``, or :setting:`storage.dbPath` if using a configuration
  file. Although the in-memory storage engine does not write data to
  the filesystem, it maintains in the ``--dbpath`` small metadata files
  and diagnostic data as well temporary files for building large
  indexes.

For example, from the command line:

```bash
mongod --storageEngine inMemory --dbpath <path>
```

Or, if using the :doc:`YAML configuration file format
</reference/configuration-options>`:

```yaml
storage:
   engine: inMemory
   dbPath: <path>
```

See `cli-mongod-inmemory` for configuration options specific to
this storage engine. Most `~bin.mongod` configuration options are
available for use with in-memory storage engine except for those
options that are related to data persistence, such as journaling or
encryption at rest configuration.

> **Note:** 
   The in-memory storage engine does not persist data after process shutdown.

.. _inmemory-concurrency:

## Transaction (Read and Write) Concurrency

Starting in version 7.0, MongoDB uses a default algorithm to dynamically
adjust the maximum number of concurrent storage engine transactions, 
or read and write tickets. The dynamic concurrent storage engine
transaction algorithm optimizes database throughput during cluster 
overload. 

> **Note:** 
   
   The dynamic algorithm also results in lower overall ticket usage, even
   under normal conditions, because the algorithm starts with a much
   lower baseline number of available tickets. As a result, when upgrading to
   MongoDB 7.0, you may observe a significant drop in ticket usage, which is
   expected behavior.

The maximum number of concurrent storage engine transactions,
or read and write tickets, never exceeds 128 read tickets and 128
write tickets and may differ across nodes in a cluster. The maximum
number of read tickets and write tickets within a single node are always
equal. 

To specify a maximum number of read and write transactions, or read and
write tickets, that the dynamic maximum can not exceed, use
:parameter:`storageEngineConcurrentReadTransactions` and
:parameter:`storageEngineConcurrentWriteTransactions`.

If you want to disable the dynamic concurrent storage engine
transactions algorithm, file a support request to work with a MongoDB
Technical Services Engineer. 

## Document Level Concurrency

The in-memory storage engine uses *document-level* concurrency control for write
operations. As a result, multiple clients can modify different
documents of a collection at the same time.

.. _inmemory-memory-use:

## Memory Use

In-memory storage engine requires that all its data (including indexes,
oplog if `~bin.mongod` instance is part of a replica set, etc.) must
fit into the specified :option:`--inMemorySizeGB <mongod --inMemorySizeGB>` command-line option
or :setting:`storage.inMemory.engineConfig.inMemorySizeGB` setting in
the `YAML configuration file`.

By default, the in-memory storage engine uses 50% of physical RAM minus
1 GB.

If a write operation would cause the data to exceed the specified
memory size, MongoDB returns with the error:

```bash
"WT_CACHE_FULL: operation would overflow cache"
```

To specify a new size, use the
:setting:`storage.inMemory.engineConfig.inMemorySizeGB` setting in the
:doc:`YAML configuration file format
</reference/configuration-options>`:

```yaml
storage:
   engine: inMemory
   dbPath: <path>
   inMemory:
      engineConfig:
         inMemorySizeGB: <newSize>
```

Or use the command-line option :option:`--inMemorySizeGB  <mongod --inMemorySizeGB>`:

```bash
mongod --storageEngine inMemory --dbpath <path> --inMemorySizeGB <newSize>
```

.. _inmemory-durability:

## Durability

The in-memory storage engine is non-persistent and does not write data
to a persistent storage. Non-persisted data includes
application data and system data, such as users, permissions, indexes,
replica set configuration, sharded cluster configuration, etc.

As such, the concept of :term:`journal` or waiting for data to become
:term:`durable` does not apply to the in-memory storage engine.

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-inmem-startup-warning.rst

Write operations that specify a write concern :writeconcern:`journaled
<j>` are acknowledged immediately. When an `~bin.mongod` instance
shuts down, either as result of the `shutdown` command or
due to a system error, recovery of in-memory data is impossible.

## Transactions

## Deployment Architectures

In addition to running as standalones, `~bin.mongod` instances that
use in-memory storage engine can run as part of a replica set or part
of a sharded cluster.

### Replica Set

You can deploy `~bin.mongod` instances that use in-memory storage
engine as part of a replica set. For example, as part of a three-member
replica set, you could have:

- two `~bin.mongod` instances run with in-memory storage engine.

- one `~bin.mongod` instance run with :doc:`WiredTiger
  </core/wiredtiger>` storage engine. Configure the WiredTiger member
  as a hidden member (i.e. :rsconf:`hidden: true <members[n].hidden>`
  and :rsconf:`priority: 0 <members[n].priority>`).

With this deployment model, only the `~bin.mongod` instances
running with the in-memory storage engine can become the primary.
Clients connect only to the in-memory storage engine `~bin.mongod`
instances. Even if both `~bin.mongod` instances running in-memory
storage engine crash and restart, they can sync from the member running
WiredTiger. The hidden `~bin.mongod` instance running with
WiredTiger persists the data to disk, including the user data, indexes,
and replication configuration information.

> **Note:** 

   In-memory storage engine requires that all its data (including oplog
   if `~bin.mongod` is part of replica set, etc.) fit into the
   specified :option:`--inMemorySizeGB <mongod --inMemorySizeGB>` command-line option or
   :setting:`storage.inMemory.engineConfig.inMemorySizeGB` setting. See
   `inmemory-memory-use`.

### Sharded Cluster

You can deploy `~bin.mongod` instances that use an in-memory 
storage engine as part of a :term:`sharded cluster`. The in-memory 
storage engine avoids disk I/O to allow for more
predictable database operation latency. In a sharded cluster, a 
:term:`shard` can consist of a single :program:`mongod` instance or a 
:term:`replica set`. For example, you could have one shard that 
consists of the following replica set:

- two `~bin.mongod` instances run with in-memory storage engine

- one `~bin.mongod` instance run with :doc:`WiredTiger
  </core/wiredtiger>` storage engine. Configure the WiredTiger member
  as a hidden member (i.e. :rsconf:`hidden: true <members[n].hidden>`
  and :rsconf:`priority: 0 <members[n].priority>`).

To this shard, add the `tag` ``inmem``. For
example, if this shard has the name ``shardC``, connect to the
`~bin.mongos` and run `sh.addShardTag()`.

For example, 

```javascript
sh.addShardTag("shardC", "inmem")
```

To the other shards, add a separate tag ``persisted`` .

```javascript
sh.addShardTag("shardA", "persisted")
sh.addShardTag("shardB", "persisted")
```

For each sharded collection that should reside on the ``inmem`` shard,
`assign to the entire chunk range` the tag
``inmem``:

```javascript
sh.addTagRange("test.analytics", { shardKey: MinKey }, { shardKey: MaxKey }, "inmem")
```

For each sharded collection that should reside across the
``persisted`` shards, `assign to the entire chunk range` the tag
``persisted``:

```javascript
sh.addTagRange("salesdb.orders", { shardKey: MinKey }, { shardKey: MaxKey }, "persisted")
```

For the ``inmem`` shard, create a database or move the database.

> **Note:** 

   Read concern level :readconcern:`"snapshot"` is not officially supported
   with the in-memory storage engine.
