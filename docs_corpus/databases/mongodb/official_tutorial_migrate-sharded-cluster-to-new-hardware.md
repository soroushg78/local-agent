.. _migrate-cluster-to-different-hardware:

# Migrate a Self-Managed Sharded Cluster to Different Hardware

The tutorial is specific to MongoDB {+latest-lts-version+}. For earlier 
versions of MongoDB, refer to the corresponding version of the MongoDB 
Manual.

Config servers for sharded clusters are 
deployed as a `replica set`. The
replica set config servers must run the :doc:`WiredTiger storage engine
</core/wiredtiger>`.

This procedure moves the components of the :term:`sharded cluster` to a
new hardware system without downtime for reads and writes.

> **Note:** While the migration is in progress, do not attempt to change to the
   `sharding-internals-config-database`. Do not use
   any operation that modifies the cluster metadata *in any way*. For
   example, do not create or drop databases, create or drop collections,
   or use any sharding commands.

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

.. _migrate-to-new-hardware-disable-balancer:

## Disable the Balancer

Disable the balancer to stop :ref:`chunk migration
<sharding-balancing>` and do not perform any metadata
write operations until the process finishes. If a migration is in
progress, the balancer will complete the in-progress migration before
stopping.

To disable the balancer, connect to one of the cluster's
`~bin.mongos` instances and issue the following method: [#autosplit-stop]_

```javascript
sh.stopBalancer()
```

To check the balancer state, issue the `sh.getBalancerState()`
method.

For more information, see `sharding-balancing-disable-temporarily`.

.. [#autosplit-stop]

   .. include:: /includes/extracts/4.2-changes-stop-balancer-autosplit.rst

.. _migrate-to-new-hardware-config-servers:

## Migrate Each Config Server Separately

Config servers for sharded clusters can be
deployed as a `replica set` (CSRS). 
Using a replica set for the config
servers improves consistency across the config servers, since MongoDB
can take advantage of the standard replica set read and write protocols
for the config data. In addition, using a replica set for config
servers allows a sharded cluster to have more than 3 config servers
since a replica set can have up to 50 members. To deploy config servers
as a replica set, the config servers must run the `storage-wiredtiger`. 

The following restrictions apply to a replica set configuration when used
for config servers:

- Must have zero `arbiters`.

- Must have no :doc:`delayed members
  </core/replica-set-delayed-member>`.

- Must build indexes (i.e. no member should have
  :rsconf:`members[n].buildIndexes` setting set to false).

For each member of the config server replica set:

> **Note:** Replace the secondary members before replacing the primary. 

   :end-before: end-for-migration-steps

.. _migrate-to-new-hardware-restart-mongos:

## Restart the ``mongos`` Instances

With replica set config servers, the `~bin.mongos` instances
specify in the :option:`--configdb <mongos --configdb>` or :setting:`sharding.configDB`
setting the config server replica set name and at least one of the
replica set members. The `~bin.mongos` instances for the sharded
cluster must specify the same config server replica set name but can
specify different members of the replica set. 

If a `~bin.mongos` instance specifies a migrated replica set member in
the :option:`--configdb <mongos --configdb>` or :setting:`sharding.configDB` setting, update
the config server setting for the next time you restart the
`~bin.mongos` instance.

For more information, see `sharding-setup-start-mongos`.

.. _migrate-to-new-hardware-shards:

## Migrate the Shards

Migrate the shards one at a time. For each shard, follow the appropriate
procedure in this section.

.. _migrate-replica-set-shard:

### Migrate a Replica Set Shard

To migrate a sharded cluster, migrate each member separately. First
migrate the non-primary members, and then migrate the :term:`primary`
last.

If the replica set has two voting members, add an :ref:`arbiter
<replica-set-arbiter-configuration>` to the replica set to ensure the set
keeps a majority of its votes available during the migration. You can
remove the arbiter after completing the migration.

.. _migrate-replica-set-shard-member:

### Migrate a Member of a Replica Set Shard

1. Shut down the `~bin.mongod` process. To ensure a
   clean shutdown, use the `shutdown` command.

#. Move the data directory (i.e., the :setting:`~storage.dbPath`)
   to the new machine.

#. Restart the `~bin.mongod` process at the new
   location.

#. Connect to the replica set's current primary.

#. If the hostname of the member has changed, use
   `rs.reconfig()` to update the :ref:`replica set configuration
   document <self-managed-replset-configuration>` with the new hostname.

   For example, the following sequence of commands updates the
   hostname for the instance at position ``2`` in the ``members``
   array:

   .. code-block:: javascript

      cfg = rs.conf()
      cfg.members[2].host = "pocatello.example.net:27018"
      rs.reconfig(cfg)

   For more information on updating the configuration document, see
   `replica-set-reconfiguration-usage`.

#. To confirm the new configuration, issue `rs.conf()`.

#. Wait for the member to recover. To check the member's state, issue
   `rs.status()`.

### Migrate the Primary in a Replica Set Shard

While migrating the replica set's primary, the set must elect a new
primary. This failover process which renders the replica set
unavailable to perform reads or accept writes for the duration of the
election, which typically completes quickly. If possible, plan the
migration during a maintenance window.

1. Step down the primary to allow the normal :ref:`failover
   <replica-set-elections>` process. To step down the primary, connect
   to the primary and issue the either the
   `replSetStepDown` command or the `rs.stepDown()`
   method. The following example shows the `rs.stepDown()`
   method:

   .. code-block:: javascript

      rs.stepDown()

#. Once the primary has stepped down and another member has become
   :replstate:`PRIMARY` state. To migrate the stepped-down primary,
   follow the `migrate-replica-set-shard-member` procedure

   You can check the output of `rs.status()` to confirm the
   change in status.

.. _migrate-to-new-hardware-enable-balancer:

## Re-Enable the Balancer

To complete the migration, re-enable the balancer to resume
`chunk migrations`.

Connect to one of the cluster's `~bin.mongos` instances and pass
``true`` to the `sh.startBalancer()` method: [#autosplit-start]_

```javascript
sh.startBalancer()
```

To check the balancer state, issue the `sh.getBalancerState()`
method.

For more information, see `sharding-balancing-enable`.

.. [#autosplit-start]

   .. include:: /includes/extracts/4.2-changes-start-balancer-autosplit.rst
