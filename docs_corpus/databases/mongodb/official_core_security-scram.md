.. _authentication-scram:

# SCRAM

.. dismissible-skills-card::
   :skill: Networking Security: Self-Managed
   :url: https://learn.mongodb.com/skills?openTab=security

Salted Challenge Response Authentication Mechanism (SCRAM) is the
default authentication mechanism for MongoDB.

When a user `authenticates`
themselves, MongoDB uses SCRAM to verify the supplied user credentials
against the user's :data:`name <admin.system.users.user>`,
:data:`password <admin.system.users.credentials>` and
:data:`authentication database <admin.system.users.db>`.

SCRAM is based on the IETF `RFC 5802
<https://tools.ietf.org/html/rfc5802>`_ standard that defines best
practices for challenge-response authentication with passwords.

> **Note:** 

   .. include:: /includes/security/fact-no-dual-auth-with-scram.rst

.. _authentication-scram-sha-1:
.. _authentication-scram-sha-256:
.. _scram-features:

## Features

The SCRAM implementation in MongoDB provides:

- A tunable work factor (the iteration count)
- Per-user random salts
- Bi-directional authentication between server and client

.. _scram-mechanisms:

### SCRAM Mechanisms

MongoDB supports the following SCRAM mechanisms:

When you create or update a SCRAM user, you can indicate:

- the SCRAM mechanism to use
- whether the server or the client digests the password

When you use ``SCRAM-SHA-256``, MongoDB requires server-side password
hashing, which means that the server digests the password. For more
information, see `db.createUser()` and
`db.updateUser()`.

## Driver Support

The minimum driver versions that support ``SCRAM`` are:

.. |driver-compatibility-heading| replace:: Version

## Additional Information

If you use `SCRAM-SHA-1`:

- :term:`md5` is necessary but is not used for cryptographic purposes,
  and

- if you use `FIPS mode`, then instead of
  `SCRAM-SHA-1` use:
  
  - `SCRAM-SHA-256`,
  - `Kerberos`,
  - `LDAP`, or
  - `X.509`

.. toctree::
   :titlesonly:
   :hidden:

   Authenticate Clients </tutorial/configure-scram-client-authentication>
