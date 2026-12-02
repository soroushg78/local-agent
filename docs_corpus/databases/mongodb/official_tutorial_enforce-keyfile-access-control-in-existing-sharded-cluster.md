=============================================================

# Update Self-Managed Sharded Cluster to Keyfile Authentication

                    

## Overview

Enforcing access control on a :term:`sharded cluster` requires configuring:

- Security between components of the cluster using
  `Internal Authentication`.

- Security between connecting clients and the cluster using
  `/core/authorization`.

For this tutorial, each member of the sharded cluster *must* use the same
internal authentication mechanism and settings. This means enforcing internal
authentication on each `~bin.mongos` and `~bin.mongod` in the cluster.

The following tutorial uses a `keyfile` to
enable internal authentication.

Enforcing internal authentication also enforces user access control. To
connect to the replica set, clients like `~bin.mongosh` need to
use a `user account`. See
`security-shardClust-enforce-access-control`.

### CloudManager and OpsManager

If Cloud Manager or Ops Manager is managing your deployment, internal
authentication is automatically enforced.

To configure Access Control on a
managed deployment, see: ``Configure Access Control for MongoDB Deployments``
in the :mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>`
or in the :opsmgr:`Ops Manager manual
</tutorial/edit-host-authentication-credentials>`.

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

### Operating System

This tutorial primarily refers to the `~bin.mongod` process.
Windows users should use the `mongod.exe` program instead.

### Keyfile Security

Keyfiles are bare-minimum forms of security and are best suited for testing or
development environments. For production environments we recommend using
`X.509 certificates`.

.. _security-shardClust-enforce-access-control:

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

See the `/core/security-users` security documentation for more
information.

### Downtime

Upgrading a sharded cluster to enforce access control requires downtime.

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

## Procedures

.. _security-update-existing-sharded-deployment-with-auth:

### Enforce Keyfile Internal Authentication on Existing Sharded Cluster Deployment

## X.509 Internal Authentication

For details on using X.509 for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.

.. seealso::

   - `/core/sharded-cluster-components`
   - `/core/sharded-cluster-requirements`
