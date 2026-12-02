.. _storage-wiredtiger:
.. _storage-wiredTiger:

# WiredTiger Storage Engine

By default, MongoDB uses the WiredTiger storage engine. For existing
deployments, if you do not specify the ``--storageEngine`` flag or the
:setting:`storage.engine` setting, `~bin.mongod` automatically
determines the storage engine from the data files in ``--dbpath`` or
:setting:`storage.dbPath`.

Deployments hosted in the following environments can use the WiredTiger
storage engine:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   All {+atlas+} deployments use the WiredTiger storage engine. However, the
   in-depth behavior described on this page applies to {+atlas-core-full+} and
   self-managed deployments only. {+atlas-infinite-full+} clusters use
   different storage layer architecture. For details, see `atlas-infinite-architecture`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. |link-topic-ing| replace:: WiredTiger memory use

.. |atlas-url| replace:: :atlas:`Memory </sizing-tier-selection/#memory>`

To learn more about |link-topic-ing| for deployments hosted in MongoDB
Atlas, see |atlas-url|.

## Operation and Limitations

The following operational notes and limitations apply to the WiredTiger
engine:

- You can't pin documents to the WiredTiger cache.
- WiredTiger doesn't reserve a portion of the cache for reads and 
  another for writes.
- WiredTiger allocates its cache to the entire `~bin.mongod`
  instance, not per database or collection.

.. _storage-wiredtiger-concurrency:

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

To view the number of allowed concurrent read and write transactions,
run `serverStatus` and check
:serverstatus:`queues.execution`.

> **Note:** 

   A low value of :serverstatus:`available` in 
   :serverstatus:`queues.execution` does not indicate a cluster 
   overload. Use the number of queued read and write tickets as 
   an indication of cluster overload.

## Document Level Concurrency

WiredTiger uses *document-level* concurrency control for write
operations. As a result, multiple clients can modify different
documents of a collection at the same time.

For most read and write operations, WiredTiger uses optimistic
concurrency control. WiredTiger uses only intent locks at the global,
database and collection levels. When the storage engine detects
conflicts between two operations, one will incur a write conflict
causing MongoDB to transparently retry that operation.

Some global operations, typically short lived operations involving
multiple databases, still require a global "instance-wide" lock.
Some other operations, such as `renameCollection`, still 
require an exclusive database lock in certain circumstances.

.. _storage-wiredtiger-checkpoints:

## Snapshots and Checkpoints

WiredTiger uses MultiVersion Concurrency Control (MVCC). At the start
of an operation, WiredTiger provides a point-in-time snapshot of the
data to the operation.

When writing to disk, WiredTiger writes all the data in a snapshot to
disk in a consistent way across all data files. The now-:term:`durable`
data act as a *checkpoint* in the data files. The *checkpoint* ensures
that the data files are consistent up to and including the last
checkpoint; that is, checkpoints can act as recovery points.

During the write of a new checkpoint, the previous checkpoint is still
valid. Even if MongoDB terminates or encounters an error while writing
a new checkpoint, MongoDB can recover from the last valid checkpoint
on restart.

The new checkpoint becomes accessible and permanent when WiredTiger's
metadata table is atomically updated to reference the new checkpoint.
Once the new checkpoint is accessible, WiredTiger frees pages from the
old checkpoints.

.. _storage-snapshot-history:

### Snapshot History Retention

You can use the :parameter:`minSnapshotHistoryWindowInSeconds` parameter
to specify how long WiredTiger keeps the snapshot history.

Increasing the value of :parameter:`minSnapshotHistoryWindowInSeconds`
increases disk usage. The server must maintain the history of older
modified values within the specified time window, and the amount of
disk space used depends on your workload.

MongoDB maintains the snapshot history in the ``WiredTigerHS.wt`` file,
located in your specified :setting:`~storage.dbPath`.

.. _storage-wiredtiger-journal:

## Journal

WiredTiger uses a write-ahead log, or journal, in combination with
`checkpoints` to ensure data
durability.

The WiredTiger journal persists all data modifications between
checkpoints. If MongoDB exits between checkpoints, it uses the journal
to replay all data modified since the last checkpoint. For information
on journal write frequency, see `journal-process`.

WiredTiger journal is compressed using the :term:`snappy` compression
library. To specify a different compression algorithm or no
compression, use the
:setting:`storage.wiredTiger.engineConfig.journalCompressor` setting.
For details on changing the journal compressor, see
`manage-journaling-change-wt-journal-compressor`.

> **Note:** 

   .. include:: /includes/extracts/wt-log-compression-limit.rst

.. seealso::

   `Journaling with WiredTiger`

.. _storage-wiredtiger-compression:

## Compression

With WiredTiger, MongoDB supports compression for all collections and
indexes. Compression minimizes storage use at the expense of additional
CPU.

By default, WiredTiger uses block compression with the :term:`snappy`
compression library for most collections and :term:`prefix compression`
for all indexes. However, the default block compression for time-series 
collections is :term:`zstd`.

For collections, the following block compression libraries are also available:

- :term:`zlib` 

- :term:`zstd` 

To specify an alternate compression algorithm or no compression, use
the :setting:`storage.wiredTiger.collectionConfig.blockCompressor`
setting.

For indexes, to disable :term:`prefix compression`, use the
:setting:`storage.wiredTiger.indexConfig.prefixCompression` setting.

Compression settings are also configurable on a per-collection and
per-index basis during collection and index creation. See
`create-collection-storage-engine-options` and
:ref:`db.collection.createIndex() storageEngine option
<createIndex-options>`.

For most workloads, the default compression settings balance storage
efficiency and processing requirements.

The WiredTiger journal is also compressed by default. For information
on journal compression, see `storage-wiredtiger-journal`.

.. _wiredtiger-RAM:

## Memory Use
