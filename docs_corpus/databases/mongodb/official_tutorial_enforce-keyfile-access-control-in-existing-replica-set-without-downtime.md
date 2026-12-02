=============================================

# Update Self-Managed Replica Set (No Downtime)

                    

## Overview

To secure against unauthorized access, enforce :ref:`authentication
<authentication>` for your deployments. Authentication
for replica sets consists of `internal authentication`
among the replica set members, and `user access control`
for clients connecting to the replica set.

If your deployment does not currently enforce authentication, you can use the
:option:`--transitionToAuth <mongod --transitionToAuth>` option to enforce
authentication without downtime.

This tutorial uses the `keyfile` internal
authentication mechanism for internal security, and
`authentication-scram`-based :ref:`role-based access controls
<authorization>` for client connections.

### Cloud Manager and Ops Manager

If you are using Cloud Manager or Ops Manager to manage your deployment,
see the respective :mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>`
or the :opsmgr:`Ops Manager manual
</tutorial/edit-host-authentication-credentials>` to enforce authentication.

### Architecture

This tutorial assumes that your replica set can elect a new
:term:`primary` after stepping down the existing primary replica set member.
This requires:

- A majority of voting replica set members available after stepping down the
  :term:`primary`.

- At least one :term:`secondary` member that is not :ref:`delayed
  <replica-set-delayed-members>`, `hidden`,
  or `Priority 0`.

### Transition State

A `~bin.mongod` running with :option:`--transitionToAuth <mongod --transitionToAuth>` accepts both
authenticated and non-authenticated connections. Clients connected to the
`~bin.mongod` during this transition state can perform read, write, and
administrative operations on any database.

### Client Access

At the end of the following procedure, the replica set rejects any
client attempting to make a non-authenticated connection. The procedure creates
`users` for client applications to use when connecting to the
replica set.

See `security-checklist-role-based-access-control` for user creation and
management best practices.

### IP Binding

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

### Passwords

> **Note:** 

   Passwords should be random, long, and complex to ensure system
   security and to prevent or delay malicious access.

.. _security-replSet-nodowntime-enable-access-control:

## Enforce Keyfile Access Control on Existing Replica Set

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

## X.509 Internal Authentication

For details on using X.509 for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.
