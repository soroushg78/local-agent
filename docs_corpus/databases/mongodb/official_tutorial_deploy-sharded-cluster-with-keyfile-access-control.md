.. _deploy-cluster-with-keyfile-auth:

# Keyfile Authentication for Self-Managed Sharded Clusters

                    

## Overview

Enforcing access control on a :term:`sharded cluster` requires configuring:

- Security between components of the cluster using
  `Internal Authentication`.

- Security between connecting clients and the cluster using
  `User Access Controls`.

For this tutorial, each member of the sharded cluster *must* use the same
internal authentication mechanism and settings. This means enforcing internal
authentication on each `~bin.mongos` and `~bin.mongod` in the cluster.

The following tutorial uses a `keyfile` to
enable internal authentication.

Enforcing internal authentication also enforces user access control. To
connect to the replica set, clients like `~bin.mongosh` need to
use a `user account`. See
`security-shardClust-deploy-access-control`.

### CloudManager and OpsManager

If you are using Cloud Manager or Ops Manager to manage your deployment,
see the respective :mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>`
or the :opsmgr:`Ops Manager manual
</tutorial/edit-host-authentication-credentials>` to enforce authentication.

## Considerations

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

### IP Binding

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

### Keyfile Security

Keyfiles are bare-minimum forms of security and are best suited for testing or
development environments. For production environments we recommend using
`X.509 certificates`.

.. _security-shardClust-deploy-access-control:

### Access Control

This tutorial covers creating the minimum number of administrative
users on the ``admin`` database *only*. For the user authentication,
the tutorial uses the default `authentication-scram`
authentication mechanism. Challenge-response security mechanisms are
best suited for testing or development environments. For production
environments, we recommend using :ref:`X.509
certificates <security-auth-x509>` or `security-ldap`
(available for MongoDB Enterprise only) or `security-kerberos`
(available for MongoDB Enterprise only).

For details on creating users for specific authentication mechanism,
refer to the specific authentication mechanism pages.

See `security-checklist-role-based-access-control` for best
practices for user creation and management.

### Users

In general, to create users for a sharded clusters, connect to the
`~bin.mongos` and add the sharded cluster users.

However, some maintenance operations require direct connections to
specific shards in a sharded cluster. To perform these operations, you
must connect directly to the shard and authenticate as a shard-local
administrative user.

Shard-local users exist only in the specific shard and should only be
used for shard-specific maintenance and configuration. You cannot
connect to the ``mongos`` with shard-local users.

This tutorial requires creating sharded cluster users, but includes
optional steps for adding shard-local users.

See the `/core/security-users` security documentation for more
information.

### Operating System

This tutorial uses the `~bin.mongod` and `~bin.mongos`
programs. Windows users should use the `mongod.exe` and
`mongos.exe` programs instead.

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

.. _security-shard-deploy-sharded-cluster-with-access-control:

## Deploy Sharded Cluster with Keyfile Access Control

The following procedures involve creating a new sharded cluster that consists
of a `~bin.mongos`, the config servers, and two shards.

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

### Create the Keyfile

```bash
openssl rand -base64 756 > <path-to-keyfile>
chmod 400 <path-to-keyfile>
```

See `internal-auth-keyfile` for additional details  and requirements
for using keyfiles.

### Distribute the Keyfile

.. _deploy-auth-cluster-create-config-server-replica-set:

### Create the Config Server Replica Set

The following steps deploys a config server replica set.

For a production deployment, deploys a config server replica set with at
least three members. For testing purposes, you can create a
single-member replica set.

Once the config server replica set (CSRS) is initiated and up, proceed
to creating the shard replica sets.

### Create the Shard Replica Sets

For a production deployment, use a replica set with at least three
members. For testing purposes, you can create a single-member replica
set.

These steps include optional procedures for adding shard-local users.
Executing them now ensures that there are users available for each
shard to perform shard-level maintenance.

### Connect a ``mongos`` to the Sharded Cluster

### Add Shards to the Cluster

To proceed, you must be connected to the `~bin.mongos` and
authenticated as the cluster administrator user for the sharded cluster.

> **Note:** 

   This is the cluster administrator for the sharded cluster and *not*
   the shard-local cluster administrator.

To add each shard to the cluster, use the `sh.addShard()`
method. If the shard is a replica set, specify the name of the replica
set and specify a member of the set. In production deployments, *all*
shards should be replica sets.

The following operation adds a single shard replica set to the cluster:

```javascript
sh.addShard( "<replSetName>/s1-mongo1.example.net:27017")
```

The following operation is an example of adding a standalone `~bin.mongod`
shard to the cluster:

```javascript
sh.addShard( "s1-mongo1.example.net:27017")
```

Repeat these steps until the cluster includes all shards. At this
point, the sharded cluster enforces access control for the cluster as
well as for internal communications between each sharded cluster
component.

### Shard a Collection

To proceed, you must be connected to the `~bin.mongos` and
authenticated as the cluster administrator user for the sharded cluster.

> **Note:** 

   This is the cluster administrator for the sharded cluster and *not*
   the shard-local cluster administrator.

To shard a collection, use the `sh.shardCollection()` method.
You must specify the full namespace of the collection and a document containing
the shard key.

Your selection of shard key affects the efficiency of sharding, as well as
your ability to take advantage of certain sharding features such as
`zones`. See the selection considerations listed
in the `sharding-shard-key-selection`.

If the collection already contains data, you must create an index on the
:term:`shard key` using the `db.collection.createIndex()` method before
using `~sh.shardCollection()`.

If the collection is empty, MongoDB creates the index as part of
`sh.shardCollection()`.

The following is an example of the `sh.shardCollection()` method:

```javascript
sh.shardCollection("<database>.<collection>", { <key> : <direction> } )
```

## Next Steps

Create users to allow clients to connect to and interact with
the sharded cluster.

See `database-user-roles` for basic built-in roles to use in creating
read-only and read-write users.

## X.509 Internal Authentication

For details on using X.509 for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.

.. seealso::

   - `/core/sharded-cluster-components`
   - `/core/sharded-cluster-requirements`
