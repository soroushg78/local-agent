.. _convert-sharded-cluster-to-replica-set:

# Convert Self-Managed Sharded Cluster to Replica Set

This tutorial describes how to convert a :term:`sharded
cluster` to a non-sharded :term:`replica set`. To convert a replica
set into a sharded cluster, see
`/tutorial/convert-replica-set-to-replicated-shard-cluster`. See the
`/sharding` documentation for more information on sharded
clusters.

This tutorial guides you through the following tasks:

1. Disable the balancer.

#. Convert the cluster to a replica set.

#. Unlock the cluster (multi-shard clusters only).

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

### Version Compatibility

The steps in this tutorial require MongoDB 6.0 or later.

### Authorization

The `fsync` and `fsyncUnlock` commands require the
:authaction:`fsync` authorization action, which can be assigned through
the :authrole:`hostManager` role or a custom role.

### Users and Roles

In a sharded cluster, MongoDB stores user and role definitions in
the ``admin`` database of the :term:`config servers <config
server>`. These definitions don't transfer to the replica set when
you convert the cluster.

Before your applications connect to the replica set, create the
users and roles that your deployment requires on the replica set.
To learn more, see `create-users` and
`manage-users-and-roles`.

### Schedule the Cluster Conversion

Convert the cluster when chunk migrations, resharding, and schema
transformations aren't typically performed.

### Reversion to Sharded Cluster

Starting in MongoDB 8.3, replica sets that were previously
sharded clusters cannot be converted back into sharded clusters.

The conversion of a sharded cluster into a replica set preserves
sharding metadata from its prior deployment, including a shard
identity document, which blocks it from again becoming a sharded
cluster. If you attempt a self-managed conversion back into a
sharded cluster, MongoDB returns an error.

To convert such replica sets into sharded clusters, contact
`technical-support`.

## Steps

## Learn More

`sharded-cluster-balancer`
