.. _csfle-reference-encryption-components:
.. _csfle-encryption-components:

# CSFLE Encryption Components

## Diagram

The following diagram illustrates the relationships between a MongoDB
driver or `~bin.mongosh` and each component of {+csfle+}
({+csfle-abbrev+}):

## Components

The following sections discuss the individual components of the preceding
diagram.

### libmongocrypt

``libmongocrypt`` is the `Apache-licensed open-source
<https://github.com/mongodb/libmongocrypt>`__ core cryptography
library used by the official MongoDB drivers and `~bin.mongosh` to 
power {+csfle+}. Some drivers may require specific integration steps to install 
or link the library.

To view steps for installing ``libmongocrypt``,
see the `libmongocrypt reference page`.

.. _csfle-reference-install-shared-lib:

### {+shared-library+}

The {+shared-library+} is a **dynamic library** that enables
your client application to perform automatic encryption. 

The {+shared-library+} is a preferred alternative to ``mongocryptd`` and does
not require you to spawn another process to perform automatic encryption.

> **Note:** 

   Starting in MongoDB 9.0, ``mongocryptd`` is deprecated. Use the
   {+shared-library+} instead.

To learn more about automatic encryption, see
:ref:`<csfle-features>`.

.. _csfle-reference-install-mongocryptd:

### mongocryptd

> **Note:** ``mongocryptd`` is Deprecated

   Starting in MongoDB 9.0, ``mongocryptd`` is deprecated. Use the
   {+shared-library+} instead. 

``mongocryptd`` is installed with `MongoDB Enterprise
Server <{+enterprise-download-link+}>`__.

When you create a CSFLE-enabled MongoDB client, the ``mongocryptd``
process starts automatically by default.

The ``mongocryptd`` process:

- Uses the specified automatic encryption rules to mark fields in 
  read and write operations for encryption.

- Prevents unsupported operations from executing on encrypted 
  fields.

- Parses the encryption schema specified for the database connection.
  Automatic encryption rules use a strict subset of JSON schema syntax.
  If the rules contain invalid automatic encryption syntax or any
  `schema validation` syntax, ``mongocryptd``
  returns an error. 

``mongocryptd`` only performs the previous functions, and doesn't
perform any of the following:

- ``mongocryptd`` doesn't perform encryption or decryption
- ``mongocryptd`` doesn't access any encryption key material
- ``mongocryptd`` doesn't listen over the network

To perform field encryption and automatic decryption, the drivers use 
the Apache-licensed `libmongocrypt
<https://github.com/mongodb/libmongocrypt>`__ 
library.

The official MongoDB drivers require access to the
``mongocryptd`` process on the client host machine. These
clients search for the ``mongocryptd`` process in the system
``PATH`` by default.

### {+key-vault-long+}

The {+key-vault-long+} is a standard MongoDB collection
that stores all {+dek-long+}s used to encrypt application data.
{+dek-long+}s are themselves encrypted using a {+cmk-long+}
({+cmk-abbr+}) prior to storage in the {+key-vault-long+}. You can host
your {+key-vault-long+} on a different MongoDB cluster than
the cluster storing your encrypted application data.

To learn more about the {+key-vault-long+}, see
`qe-reference-keys-key-vaults`.

### {+kms-long+}

The {+kms-long+} ({+kms-abbr+}) stores the
{+cmk-long+} ({+cmk-abbr+}) used to encrypt {+dek-long+}s.

To view a list of all {+kms-abbr+} providers MongoDB supports,
see `qe-fundamentals-kms-providers`.

### MongoDB Cluster

The MongoDB cluster which stores the encrypted data may also enforce
{+csfle+}. For more information on server-side schema enforcement,
see `csfle-reference-server-side-schema`.
