.. _configure-mdb-for-fips:

# Configure MongoDB for FIPS

.. |arrow| unicode:: U+27A4

.. _fips-overview:

## Overview

The Federal Information Processing Standard (FIPS) is a U.S. government
computer security standard used to certify software modules and
libraries that encrypt and decrypt data securely.  You can configure
MongoDB to run with a FIPS 140-2 certified library
for OpenSSL. Configure FIPS to run by default or as needed from the
command line.

> **Note:** MongoDB and FIPS

   FIPS is a property of the encryption system and not the access 
   control system. However, if your environment requires FIPS compliant 
   encryption *and* access control, you must ensure that the access 
   control system uses only FIPS-compliant encryption.

   MongoDB's FIPS support covers the way that MongoDB uses SSL/TLS
   libraries for network encryption, SCRAM authentication, and X.509
   authentication. If you use Kerberos or LDAP authentication, you must
   ensure that these external mechanisms are FIPS-compliant.

> **Note:** 

   .. include:: /includes/fact-tls-1.0.rst

   .. |binary| replace:: MongoDB

## Platform Support

.. _`MongoDB Enterprise`: http://www.mongodb.com/products/mongodb-enterprise-advanced

FIPS mode is only available with `MongoDB Enterprise`_ edition. See
`/administration/install-enterprise` to download and install
`MongoDB Enterprise`_.

FIPS mode is supported on the following platforms:

## OpenSSL3 Support

Starting in MongoDB 6.0.7, FIPS mode supports 
`OpenSSL3 <https://www.openssl.org/docs/man3.0/man7/migration_guide.html>`__
for the following operating systems:

- Ubuntu 22.04
- RHEL 9 
- Amazon Linux 2023

Starting in MongoDB 8.0, FIPS mode supports OpenSSL3 for Amazon Linux
2023.3.

## Configuring FIPS

Select the tab below for your platform:

   .. tab:: Windows
      :tabid: windows-fips-config

      Prerequisites

      Microsoft provides the following resource on configuring FIPS mode for
      Windows 10 and Windows Server 2016 or later:

      .. _`FIPS 140-2 Validation on Windows`: https://docs.microsoft.com/en-us/windows/security/threat-protection/fips-140-validation

      |arrow| `FIPS 140-2 Validation on Windows`_

      Once you have configured your Windows system to support FIPS-compliant
      operation, follow the steps below to configure your
      `~bin.mongod` or `~bin.mongos` instance to operate in
      FIPS mode.

      Procedure

      A. Configure MongoDB to use TLS/SSL

      See `/tutorial/configure-ssl` for details about configuring your
      deployment to use TLS/SSL. Ensure that your certificate is
      FIPS-compliant.

      B. Run MongoDB instance in FIPS mode

      Perform these steps after you `/tutorial/configure-ssl`.

      .. include:: /includes/steps/fips-config-windows.rst

      C. Confirm that FIPS mode is running

      Check the server log file for a message that FIPS is active:

      .. code-block:: bash

        FIPS 140-2 mode activated

   .. tab:: macOS
      :tabid: macos-fips-config

      Prerequisites

      Supported versions of macOS are FIPS-compliant by default. Check the
      documentation for your version of macOS to verify its compliance
      status. For example, Apple provides the following resource for
      macOS 10.14:

      .. _`Apple FIPS Cryptographic Modules for 10.14`: https://support.apple.com/en-us/HT209638

      |arrow| `Apple FIPS Cryptographic Modules for 10.14`_

      On compliant versions of macOS, follow the steps below to configure your
      `~bin.mongod` or `~bin.mongos` instance to operate in
      FIPS mode.

      Procedure

      A. Configure MongoDB to use TLS/SSL

      See `/tutorial/configure-ssl` for details about configuring your
      deployment to use TLS/SSL. Ensure that your certificate is
      FIPS-compliant.

      B. Run MongoDB instance in FIPS mode

      Perform these steps after you `/tutorial/configure-ssl`.

      .. include:: /includes/steps/fips-config.rst

      C. Confirm that FIPS mode is running

      Check the server log file for a message that FIPS is active:

      .. code-block:: bash

        FIPS 140-2 mode activated

## Additional Considerations

### SCRAM SHA and FIPS Mode

Starting in MongoDB 5.1, instances running in 
`FIPS mode` have the 
`SCRAM-SHA-1 authentication mechanism`
disabled by default. You can enable the :ref:`SCRAM-SHA-1 authentication
mechanism <authentication-parameters>` with the
:ref:`setParameter.authenticationMechanisms
<set-parameter-authenticationMechanisms-code>` command.

This change will not affect drivers which target MongoDB 
`setFeatureCompatibilityVersion` 4.0+.

Starting in MongoDB 8.3, you cannot specify ``SCRAM-SHA-1`` for 
:parameter:`authenticationMechanisms` while also specifying 
:option:`mongod --tlsFIPSMode` or :option:`mongos --tlsFIPSMode`.

If you try to specify ``SCRAM-SHA-1`` for ``authenticationMechanisms`` while 
also specifying ``--tlsFIPSMode``, the server throws an error and 
logs a message similar to the following:

```none
SCRAM-SHA-1 is not allowed in FIPS mode.
```

If you use `SCRAM-SHA-1`:

- :term:`md5` is necessary but is not used for cryptographic purposes,
  and

- if you use `FIPS mode`, then instead of
  `SCRAM-SHA-1` use:
  
  - `SCRAM-SHA-256`,
  - `Kerberos`,
  - `LDAP`, or
  - `X.509`

### ``mongod``, ``mongos``, and FIPS Mode

If you configure `~bin.mongod` and `~bin.mongos` to use
FIPS mode, ``mongod`` and ``mongos`` use FIPS-compliant connections.

### Database Tools and FIPS Mode

The following programs no longer support the 
``--sslFIPSMode`` option:

- `~bin.mongodump`
- `~bin.mongoexport`
- `~bin.mongofiles`
- `~bin.mongoimport`
- `~bin.mongorestore`
- `~bin.mongostat`
- `~bin.mongotop`

If you configure `~bin.mongod` and `~bin.mongos` to use
FIPS mode, the preceding database tools use FIPS-compliant connections 
automatically.

### MongoDB Shell and FIPS Mode

The default `~bin.mongosh` distribution:

- Contains OpenSSL 3.
- Uses FIPS-compliant connections to `~bin.mongod` and
  `~bin.mongos` if you configure ``mongod`` and ``mongos`` to
  use FIPS mode.

MongoDB also provides a MongoDB Shell distribution that can use:

- OpenSSL 1.1 and OpenSSL 3 installed on your server.
- ``--tlsFIPSMode`` option, which enables the ``mongosh`` FIPS mode.

.. seealso::

   - To download MongoDB Shell distributions that contain OpenSSL 1.1
     and OpenSSL 3, go to the `MongoDB Download Center
     <https://www.mongodb.com/try/download/shell>`__.
   - `mdb-shell-install`
