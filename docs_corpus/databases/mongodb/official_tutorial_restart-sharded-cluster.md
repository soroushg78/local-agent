.. _restart-sharded-cluster:

# Restart a Self-Managed Sharded Cluster

The tutorial is specific to MongoDB {+latest-lts-version+}. For earlier 
versions of MongoDB, refer to the corresponding version of the MongoDB 
Manual.

This procedure demonstrates the shutdown and startup sequence for restarting
a sharded cluster. Stopping or starting the components of a sharded cluster
in a different order may cause communication errors between members. For
example, `shard` servers may appear to hang
if there are no `config servers`
available.

> **Note:** This procedure should only be performed during a planned
   maintenance period. During this period, applications should stop
   all reads and writes to the cluster in order to prevent potential
   data loss or reading stale data.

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

.. _shutdown-sharded-cluster:

## Disable the Balancer

Disable the balancer to stop :ref:`chunk migration
<sharding-balancing>` and do not perform any metadata
write operations until the process finishes. If a migration is in
progress, the balancer will complete the in-progress migration before
stopping.

To disable the balancer, connect to one of the cluster's
`~bin.mongos` instances and issue the following command: [#autosplit-stop]_

```javascript
sh.stopBalancer()
```

To check the balancer state, issue the `sh.getBalancerState()`
command.

For more information, see `sharding-balancing-disable-temporarily`.

.. [#autosplit-stop]

   .. include:: /includes/extracts/4.2-changes-stop-balancer-autosplit.rst

## Stop Sharded Cluster

.. _start-sharded-cluster:

## Start Sharded Cluster

## Re-Enable the Balancer

Re-enable the balancer to resume
`chunk migrations`.

Connect to one of the cluster's `~bin.mongos` instances and run
the `sh.startBalancer()` command: [#autosplit-start]_

```javascript
sh.startBalancer()
```

To check the balancer state, issue the `sh.getBalancerState()`
command.

For more information, see `sharding-balancing-enable`.

.. [#autosplit-start]

   .. include:: /includes/extracts/4.2-changes-start-balancer-autosplit.rst

## Validate Cluster Accessibility

Connect a `mongo` shell to one of the cluster's
`mongos` processes. Use `sh.status()`
to check the overall cluster status.

To confirm that all shards are accessible and communicating, insert
test data into a temporary sharded collection. Confirm that data is
being split and migrated between each shard in your cluster. You can
connect a `mongo` shell to each shard primary and
use `db.collection.find()` to validate that the data was
sharded as expected.

> **Note:** To prevent potential data loss or reading stale data,
   do not start application reads and writes to the cluster
   until after confirming the cluster is healthy and accessible.
