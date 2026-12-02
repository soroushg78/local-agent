====================================================

# Update Sharded Cluster to Keyfile Auth (No Downtime)

                    

## Overview

> **Note:** 

   The following procedure applies to sharded clusters using MongoDB
   3.4 or later.

   Earlier versions of MongoDB do not support no-downtime upgrade. For
   sharded clusters using earlier versions of MongoDB, see
   `/tutorial/enforce-keyfile-access-control-in-existing-sharded-cluster`.

A MongoDB sharded cluster can enforce :ref:`user authentication
<authentication>` as well as :ref:`internal authentication
<inter-process-auth>` of its components to secure against unauthorized
access.

The following tutorial describes a procedure using
:setting:`security.transitionToAuth` to transition an existing sharded
cluster to enforce authentication without incurring downtime.

Before you attempt this tutorial, please familiarize yourself with the
contents of this document.

## Considerations

### Cloud Manager and Ops Manager

If you are using Cloud Manager or Ops Manager to manage your deployment,
refer to *Configure Access Control for MongoDB Deployments*
in the :mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>`
or :opsmgr:`Ops Manager manual
</tutorial/edit-host-authentication-credentials>` to enforce authentication.

### IP Binding

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

### Internal and Client Authentication Mechanisms

This tutorial configures authentication using
`authentication-scram` for client authentication and a
`keyfile` for internal authentication.

Refer to the `authentication` documentation for a complete list of
available client and internal authentication mechanisms.

### Architecture

This tutorial assumes that each shard replica set, as well as the config
server replica set, can elect a new :term:`primary` after stepping down its
existing primary.

A replica set can elect a primary only if both of the following conditions are
true:

- A majority of voting replica set members are available after stepping down
  the :term:`primary`.

- There is at least one available :term:`secondary` member that is not
  `delayed`, :ref:`hidden
  <replica-set-hidden-members>`, or :ref:`Priority 0
  <replica-set-secondary-only-members>`.

### Minimum number of ``mongos`` instances

Ensure your sharded cluster has at least two mongos instances
available. This tutorial requires restarting each `~bin.mongos` in
the cluster. If your sharded cluster has only one `~bin.mongos`
instance, this results in downtime during the period that the
`~bin.mongos` is offline.

.. _security-shardcluster-nodowntime-enable-access-control:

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

## Enforce Keyfile Access Control on an Existing Sharded Cluster

### Create and Distribute the Keyfile

```bash
openssl rand -base64 755 > <path-to-keyfile>
chmod 400 <path-to-keyfile>
```

For more information on using keyfiles for internal authentication, refer to
`internal-auth-keyfile`.

.. _security-shardcluster-nodowntime-adminusers-clientusers:

### Configure Sharded Cluster Admin User and Client Users

You must connect to a `~bin.mongos` to complete the steps in this
section. The users created in these steps are cluster-level users and
cannot be used for accessing individual shard replica sets.

### Transition Each ``mongos`` Instance to Enforce Authentication

At the end of this section, all `~bin.mongos` instances in the
sharded cluster are running with :setting:`security.transitionToAuth`
and :setting:`security.keyFile` internal authentication.

### Transition Config Server Replica Set Members to Enforce Authentication

At the end of this section, all `~bin.mongod` instances in the config
server replica set is running with :setting:`security.transitionToAuth` and
:setting:`security.keyFile` internal authentication.

### Transition Each Shard Replica Set Members to Enforce Authentication

Create the shard-local administrator
++++++++++++++++++++++++++++++++++++

In a sharded cluster that enforces authentication, each shard replica
set should have its own :ref:`shard-local administrator
<shard-local-users>`. You cannot use a shard-local administrator for
one shard to access another shard or the sharded cluster.

Connect to the :term:`primary` member of each shard replica set and create a
user with the `db.createUser()` method, assigning it the following
roles:

- :authrole:`clusterAdmin` on the ``admin`` database
- :authrole:`userAdmin` roles on the ``admin`` database

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

```javascript
admin = db.getSiblingDB("admin")
admin.createUser(
  {
    user: "admin",
    pwd: passwordPrompt(),  // or cleartext password
    roles: [
      { role: "clusterAdmin", db: "admin" },
      { role: "userAdmin", db: "admin" }
    ]
  }
)
```

At the completion of this tutorial, if you want to connect to the shard
to perform maintenance operation that require direct connection to a
shard, you must authenticate as the shard-local administrator.

> **Note:** 

   Direct connections to a shard should only be for shard-specific
   maintenance and configuration. In general, clients should connect to
   the sharded cluster through the `~bin.mongos`.

Procedure
+++++++++

Transitioning one shard replica set at a time, repeat these steps for
each shard replica set in the sharded cluster.

At this point in the tutorial, every component of the sharded cluster is
running with ``--transitionToAuth`` and :setting:`security.keyFile`
internal authentication. The sharded cluster has at least one administrative
user, and each shard replica set has a shard-local administrative user.

The remaining sections involve taking the sharded cluster out of the
transition state to fully enforce authentication.

### Restart Each ``mongos`` Instance without ``transitionToAuth``

> **Note:** 

  At the end of this section, clients must specify authentication
  credentials to connect to the sharded cluster. Update clients to specify
  authentication credentials *before* completing this section to avoid loss of
  connectivity.

To complete the transition to fully enforcing authentication in the
sharded cluster, you must restart each `~bin.mongos` instance without
the :setting:`security.transitionToAuth` setting.

At the end of this section, all `~bin.mongos` instances enforce client
authentication and :setting:`security.keyFile` internal authentication.

### Restart Each Config Server Replica Set Member without ``transitionToAuth``

> **Note:** 

  At the end of this step, clients must specify authentication credentials to
  connect to the config server replica set. Update clients to specify
  authentication credentials *before* completing this section to avoid loss of
  connectivity.

To complete the transition to fully enforcing authentication in the
sharded cluster, you must restart each `~bin.mongod` instance without
the :setting:`security.transitionToAuth` setting.

At the end of this section, all `~bin.mongod` instances in the config
server replica set enforce client authentication and
:setting:`security.keyFile` internal authentication.

### Restart Each Member in Each Shard Replica Set without ``transitionToAuth``

> **Note:** 

  At the end of this step, clients must specify authentication credentials to
  connect to the shard replica set. Update clients to specify authentication
  credentials *before* completing this section to avoid loss of connectivity.

To complete the transition to fully enforcing authentication in the sharded
cluster, you must restart every member of every shard replica set in the
sharded cluster without the :setting:`security.transitionToAuth` setting.

Transitioning one shard replica set at a time, repeat these steps for
each shard replica set in the sharded cluster.

At the end of this section, all `~bin.mongos` and `~bin.mongod`
instances in the sharded cluster enforce client authentication and
:setting:`security.keyFile` internal authentication. Clients can only connect
to the sharded cluster by using the configured client authentication mechanism.
Additional components can only join the cluster by specifying the correct
keyfile.

## X.509 Certificate Internal Authentication

MongoDB supports X.509 certificate authentication for use with a secure TLS/SSL
connection. Sharded cluster members and replica set members can use X.509
certificates to verify their membership to the cluster or the replica set
instead of using `internal-auth-keyfile`.

For details on using X.509 certificates for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

`/tutorial/upgrade-keyfile-to-x509` describes how to upgrade a
deployment's internal auth mechanism from keyfile-based authentication to X.509
certificate-based auth.
