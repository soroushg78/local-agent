=========================================================

# Update Self-Managed Replica Set to Keyfile Authentication

                    

## Overview

Enforcing access control on an existing :term:`replica set` requires
configuring:

- Security between members of the replica set using
  `Internal Authentication`, and

- Security between connecting clients and the replica set using
  `User Access Controls`.

For this tutorial, each member of the replica set uses the same internal
authentication mechanism and settings.

Enforcing internal authentication also enforces user access control. To
connect to the replica set, clients like `~bin.mongosh` need to
use a `user account`. See
`security-replSet-auth-access-control`.

### Cloud Manager and Ops Manager

If Cloud Manager or Ops Manager is managing your deployment, see the
:mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>` or the :opsmgr:`Ops
Manager manual </tutorial/edit-host-authentication-credentials>` for
enforcing access control.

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

This tutorial uses the `~bin.mongod` programs. Windows users should
use the `mongod.exe` program instead.

### Keyfile Security

Keyfiles are bare-minimum forms of security and are best suited for testing or
development environments. For production environments we recommend using
`X.509 certificates`.

.. _security-replSet-auth-access-control:

### Users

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

### Downtime

The following procedure for enforcing access control requires downtime.
For a procedure that does not require downtime, see
`/tutorial/enforce-keyfile-access-control-in-existing-replica-set-without-downtime`
instead.

.. _security-enable-access-control-replica-set:

## Enforce Keyfile Access Control on Existing Replica Set

## X.509 Internal Authentication

For details on using X.509 for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.
