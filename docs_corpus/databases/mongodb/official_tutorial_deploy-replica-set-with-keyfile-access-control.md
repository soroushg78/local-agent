.. _deploy-repl-set-with-keyfile:
.. _deploy-repl-set-with-auth:

# Deploy Self-Managed Replica Set With Keyfile Authentication

## Overview

Enforcing access control on a :term:`replica set` requires configuring:

- Security between members of the replica set using
  `Internal Authentication`.

- Security between connecting clients and the replica set using
  `authorization`.

For this tutorial, each member of the replica set uses the same internal
authentication mechanism and settings.

Enforcing internal authentication also enforces user access control. To
connect to the replica set, clients like `~bin.mongosh` need to
use a `user account`. See
`security-repSetDeploy-access-control`.

### Cloud Manager and Ops Manager

If you are currently using or are planning to use Cloud Manager or Ops
Manager, see the :mms-docs:`Cloud Manager manual
</tutorial/edit-host-authentication-credentials>` or the :opsmgr:`Ops
Manager manual </tutorial/edit-host-authentication-credentials>`.
Both guides describe how to enforce access control.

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

### Operating System

The tutorial primarily refers to the `~bin.mongod` process.
Windows users should use the `mongod.exe` program instead.

### Keyfile Security

Use keyfiles only for testing and development environments because
of their limited manageability and cryptographic strength. For
production environments, use :ref:`X.509 certificates
<security-auth-x509>`, which offer stronger security features, better
key management, and individual authentication.

.. _security-repSetDeploy-access-control:

### Users and Authentication Mechanisms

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

.. _security-replica-deploy-with-access-control:

## Deploy New Replica Set with Keyfile Access Control

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

.. _step-1-keyfile:

## X.509 Internal Authentication

For details on using X.509 for internal authentication, see
`/tutorial/configure-x509-member-authentication`.

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.
