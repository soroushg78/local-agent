===================================================

# Change a Self-Managed Sharded Cluster to WiredTiger

> **Note:** 

   You must upgrade to WiredTiger. MongoDB removed the deprecated MMAPv1 storage 
   engine in version 4.2. 

Use this tutorial to update a sharded cluster to use :ref:`WiredTiger 
<storage-wiredtiger>`.

## Considerations

### Downtime

If you change the host or port of any :term:`shard`, you must update
the shard configuration as well.

.. _sharded-cluster-mmapv1-wt-4.0-psa:

### PSA 3-member Architecture

The :readconcern:`"majority"` read concern,
available for WiredTiger, is enabled by default. However,
if you have a three-member shard replica set with a
primary-secondary-arbiter (PSA) architecture, you can disable
:readconcern:`"majority"` read concern for that shard replica set.
Disabling :readconcern:`"majority"` for a three member PSA architecture
avoids possible cache-pressure build up.

> **Note:** 

   .. include:: /includes/extracts/changestream-disable-rc-majority.rst

   .. include:: /includes/fact-disable-majority-rc-rollbacks.rst

   .. include:: /includes/extracts/transactions-read-concern-majority.rst

For more information on PSA architecture and read concern
:readconcern:`"majority"`, see `disable-read-concern-majority`.

### Default Bind to Localhost

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

### Config Servers

Config servers must be deployed as replica sets (CSRS). As such, config
servers already use the WiredTiger storage engine.

### XFS and WiredTiger

With the WiredTiger storage engine, using XFS for data bearing nodes is
recommended on Linux. For more information, see
`prod-notes-linux-file-system`.

### MMAPv1 Only Restrictions

Once upgraded to WiredTiger, your WiredTiger deployment is **not**
subject to the following MMAPv1-only restrictions:

## Before You Begin

Starting in MongoDB 8.0, you can use the 
:authrole:`directShardOperations` role to perform maintenance operations 
that require you to execute commands directly against a shard.

> **Note:** 

   Running commands using the ``directShardOperations`` role can
   cause your cluster to stop working correctly and may cause data
   corruption. Only use the ``directShardOperations`` role for
   maintenance purposes or under the guidance of MongoDB support.
   Stop using the ``directShardOperations`` role when you finish
   performing maintenance operations.

## Procedure

For each replica set :term:`shard <shard>`, to change the storage
engine to WiredTiger:

### A. Update the secondary members to WiredTiger.

Update the secondary members one at a time:

Repeat the steps for the remaining secondary members, updating them one
at a time.

### B. Step down the primary.

Once all the secondary members have been upgraded to WiredTiger,
connect `~bin.mongosh` to the primary and use
`rs.stepDown()` to step down the primary and force an election
of a new primary.

```javascript
rs.stepDown()
```

### C. Update the old primary.

When the primary has stepped down and become a secondary, update the
secondary to use WiredTiger as before:

Repeat the procedure for the other shards.

.. |seemore| replace:: See `sharded-cluster-mmapv1-wt-4.0-psa`.
