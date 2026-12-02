.. _sharding-procedure-setup:

# Deploy a Self-Managed Sharded Cluster

## Overview

This tutorial involves creating a new sharded cluster that consists of a
`~bin.mongos`, the config server replica set, and two shard
replica sets.

## Considerations

### Connectivity

Each member of a sharded cluster must be able to connect to *all* other
members in the cluster. This includes all shards and config servers.
Ensure that network and security systems, including all interface and
firewalls, allow these connections.

### Hostnames and Configuration

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

### Localhost Deployments

If you use either ``localhost`` or its IP address as the hostname
portion of any host identifier, you *must* use that identifier as the
host setting for any other MongoDB component in the cluster.

For example, the `sh.addShard()` method takes a ``host``
parameter for the hostname of the target shard. If you set ``host`` to
``localhost``, you must then use ``localhost`` as the host for all other
shards in the cluster.

### Security

This tutorial does *not* include the required steps for configuring
`/core/security-internal-authentication` or
`/core/authorization`.

In production environments, sharded clusters should employ at
minimum `/core/security-x.509` security for internal authentication
and client access.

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

.. _deploy-sharded-cluster:
.. _sharding-deploy-sharded-cluster:

## Procedure

.. _sharding-setup-start-cfgsrvr:

### Create the Config Server Replica Set

The following steps deploys a config server replica set.

For a production deployment, deploy a config server replica set with at
least three members. For testing purposes, you can create a
single-member replica set.

> **Note:** 

   The config server replica set must not use the same name as any of
   the shard replica sets.

For this tutorial, the config server replica set members are associated
with the following hosts:

Once the config server replica set (CSRS) is initiated and up, proceed
to creating the shard replica sets.

.. _sharding-setup-start-shard-replica-set:

### Create the Shard Replica Sets

For a production deployment, use a replica set with at least three
members. For testing purposes, you can create a single-member replica
set.

> **Note:** 

   Shard replica sets must not use the same name as the config server replica set.

For each shard, use the following steps to create the shard replica set:

.. _sharding-setup-start-mongos:

### Start a ``mongos`` for the Sharded Cluster

Start a `~bin.mongos` using either a configuration file or a
command line parameter to specify the config servers.

At this point, your sharded cluster consists of the
`~bin.mongos` and the config servers.  You can now connect to
the sharded cluster using `~bin.mongosh`.

### Connect to the Sharded Cluster

Connect `~bin.mongosh` to the `~bin.mongos`. 
Specify the ``host`` and ``port`` on which the ``mongos`` is running:

```bash
mongosh --host <hostname> --port <port>
```

Once you have connected `~bin.mongosh` to the
`~bin.mongos`, continue to the next procedure to add shards to
the cluster.

.. _sharding-setup-add-shards:

### Add Shards to the Cluster

In a `~bin.mongosh` session that is connected to the
`~bin.mongos`, use the `sh.addShard()` method to add
each shard to the cluster.

The following operation adds a single shard replica set to the cluster:

```javascript
sh.addShard( "<replSetName>/s1-mongo1.example.net:27018,s1-mongo2.example.net:27018,s1-mongo3.example.net:27018")
```

Repeat these steps until the cluster includes all desired shards.

.. _sharding-setup-shard-collection:
.. _deploy-hashed-sharded-cluster-shard-collection:
.. _deploy-ranged-sharded-cluster-shard-collection:

### Shard a Collection

To shard a collection, connect `~bin.mongosh` to the
`~bin.mongos` and use the `sh.shardCollection()` method. 

> **Note:** Sharding and Indexes

   If the collection already contains data, you must
   `create an index` that supports the
   :term:`shard key` before sharding the collection. If the collection
   is empty, MongoDB creates the index as part of
   `sh.shardCollection()`.

MongoDB provides two strategies to shard collections:

- `Hashed sharding` uses a
  `hashed index` of a single field as the
  :term:`shard key` to partition data across your sharded cluster.

  .. code-block:: javascript

     sh.shardCollection("<database>.<collection>", { <shard key field> : "hashed" } )

- `Range-based sharding` can use multiple
  fields as the shard key and divides data into contiguous ranges
  determined by the shard key values.

  .. code-block:: javascript

     sh.shardCollection("<database>.<collection>", { <shard key field> : 1, ... } )

### Shard Key Considerations

Your selection of shard key affects the efficiency of sharding,
as well as your ability to take advantage of certain sharding
features such as `zones`. To learn how to choose
an effective shard key, see `sharding-shard-key-selection`.

`~bin.mongosh` provides the method `convertShardKeyToHashed()`. 
This method uses the same hashing function as the hashed index and
can be used to see what the hashed value would be for a key.

.. seealso::

   - For hashed sharding shard keys, see
     `hashed-sharding-shard-key`
     
   - For ranged sharding shard keys, see
     `sharding-ranged-shard-key`

.. toctree::
   :titlesonly:
   :hidden:

   Tiered Hardware for Varying SLA or SLO </tutorial/sharding-tiered-hardware-for-varying-slas>
