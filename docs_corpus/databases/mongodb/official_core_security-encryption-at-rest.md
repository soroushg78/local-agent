.. _security-encryption-at-rest:

# Encryption at Rest

.. dismissible-skills-card::
   :skill: Encryption At Rest Operations
   :url: https://learn.mongodb.com/skills?openTab=security

Encryption at rest, when used in conjunction with transport encryption
and security policies that protect relevant accounts, passwords, and
encryption keys, can help ensure compliance with security and privacy
standards, including HIPAA, PCI-DSS, and FERPA.

> **Note:** 

   This page describes encryption at rest for self-managed deployments
   using MongoDB Enterprise. On {+atlas-infinite-cluster+}s,
   encryption at rest is always enabled. You can use the default configuration,
   or manage your own encryption keys. To learn more, see `Atlas Infinite`.

.. _encrypted-storage-engine:

## Encrypted Storage Engine

> **Note:** Enterprise Feature

   Available in MongoDB Enterprise only.

> **Note:** Available for the WiredTiger Storage Engine only.

MongoDB Enterprise 3.2 introduces a native encryption option for the
WiredTiger storage engine. This feature allows MongoDB to encrypt data
files such that only parties with the decryption key can decode and
read the data.

### Encryption Process

> **Note:** 

   .. include:: /includes/fact-aes.rst

If encryption is enabled, the default encryption mode that MongoDB
Enterprise uses is the ``AES256-CBC`` (or 256-bit Advanced Encryption
Standard in Cipher Block Chaining mode) via OpenSSL. AES-256 uses a
symmetric key, meaning the same key to encrypt and decrypt text. MongoDB
Enterprise for Linux also supports authenticated encryption
``AES256-GCM`` (or 256-bit Advanced Encryption Standard in
Galois/Counter Mode). 

The Encrypted Storage Engine uses the certified cryptography provider 
of the underlying operating system to perform cryptographic operations.
For example, a MongoDB installation on a Linux operating system 
uses the OpenSSL ``libcrypto`` FIPS-140 module.

To run MongoDB in a FIPS-compliant mode:

#. Configure the operating system to run in FIPS-enforcing mode.

#. Configure MongoDB to enable the :setting:`net.tls.FIPSMode` setting.

#. Restart the ``mongod`` or ``mongos``.

#. Check the server log file to confirm that FIPS mode is enabled. If FIPS mode is enabled, the message ``FIPS 140-2 mode activated`` appears in the log file.

For more information, see `configure-mdb-for-fips`.

> **Note:** AES256-GCM and Filesystem Backups

   .. include:: /includes/fact-aes256-backups.rst

The data encryption process includes:

- Generating a master key.

- Generating keys for each database.

- Encrypting data with the database keys.

- Encrypting the database keys with the master key.

The encryption occurs transparently in the storage layer, meaning
all data files are fully encrypted from a filesystem perspective,
and data only exists in an unencrypted state in memory and during
transmission.

To encrypt all of MongoDB's network traffic, you can use TLS/SSL
(Transport Layer Security/Secure Sockets Layer). See
`/tutorial/configure-ssl` and
`configure-client-tls-tutorial`.

### Key Management

> **Note:** Secure management of the encryption keys is critical.

The database keys are internal to the server and are only paged to disk
in an encrypted format. MongoDB never pages the master key to disk
under any circumstances.

Only the master key is external to the server (which means it is kept separate
from the data and the database keys), and requires external management. To
manage the master key, MongoDB's encrypted storage engine supports two
key management options:

- Integration with a third party key management appliance via the Key
  Management Interoperability Protocol (KMIP). **Recommended**

  .. note::

     .. include:: /includes/fact-required-kmip-ops.rst

- Local key management via a keyfile.

To configure MongoDB for encryption and use one of the two key
management options, see
`/tutorial/configure-encryption`.

### Encryption and Replication

Encryption is not a part of replication:

- Master keys and database keys are not replicated, and

- Data is not natively encrypted over the wire.

Although you could reuse the same key for the nodes, MongoDB recommends
the use of individual keys for each node as well as the use of
transport encryption.

For details, see `rotate-encryption-keys`.

.. _security-encryption-at-rest-audit-log:

### Audit Log

Available in MongoDB Enterprise only.

### Use KMIP Server to Manage Keys for Encrypting the MongoDB Audit Log

Starting in MongoDB 6.0 Enterprise, you can securely manage the keys for
encrypting the MongoDB audit log using an external Key Management
Interoperability Protocol (KMIP) server.

KMIP simplifies the management of cryptographic keys and eliminates the
use of non-standard key management processes.

The default KMIP protocol version is 1.2. You can configure MongoDB to
use KMIP version 1.0 or 1.1 in the MongoDB server :ref:`configuration
file <configuration-options>`.

To use a KMIP server with audit log encryption, configure these settings
and parameters:

- :setting:`auditLog.auditEncryptionKeyIdentifier` setting
- :setting:`auditLog.compressionMode` setting
- :parameter:`auditEncryptionHeaderMetadataFile` parameter
- :parameter:`auditEncryptKeyWithKMIPGet` parameter

For testing audit log encryption, you can also use the
:setting:`auditLog.localAuditKeyFile` setting.

Starting in MongoDB 6.0, if you need to downgrade to an earlier MongoDB
version, you must first disable audit log encryption by removing
:setting:`auditLog.auditEncryptionKeyIdentifier` or
:setting:`auditLog.localAuditKeyFile`. Existing encrypted audit logs
remain encrypted, and you can keep any procedures you have developed for
storage and processing of encrypted logs.

> **Note:** 

   For audit log encryption, the audit log destination must be a
   file. :term:`syslog` cannot be used as the destination.

### Unencrypted Audit Log and Process Log

Use this section if you are not using a Key Management
Interoperability Protocol (KMIP) server for audit log
encryption.

The audit log file is not encrypted as a part of MongoDB's encrypted
storage engine. A `~bin.mongod` running with :ref:`logging
<monitoring-standard-loggging>` may output potentially sensitive
information to log files as a part of normal operations, depending on
the configured `log verbosity`.

Use the :setting:`security.redactClientLogData` setting to prevent
potentially sensitive information from entering the ``mongod`` process
log. Setting :setting:`~security.redactClientLogData` reduces detail in
the log and may complicate log diagnostics.

See the `log redaction` manual entry for
more information.

.. _app-level-encryption:

## Application Level Encryption

Starting in MongoDB 7.0, you can use `qe-manual-feature-qe` to
enable end-to-end encryption. For details on getting started, see
`qe-quick-start`.

For a list of MongoDB's certified partners,
refer to the `Partners List <https://www.mongodb.com/partners/list>`_.

.. toctree::
   :titlesonly:
   :hidden:

   Configure </tutorial/configure-encryption>
   Rotate Keys </tutorial/rotate-encryption-key>
