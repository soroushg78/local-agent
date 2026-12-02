.. _qe-fundamentals-manual-encryption:

# {+qe+} with {+manual-enc-title+}

## Overview

{+manual-enc-first+} provides fine-grained control over security, at 
the cost of increased complexity when configuring collections and
writing code for MongoDB Drivers. With {+manual-enc+}, you specify how
to encrypt fields in your document for each operation you
perform on the database, and you include this logic throughout your application.

{+manual-enc-first+} is available in the following MongoDB products:

- MongoDB Community Server
- MongoDB Enterprise Advanced
- MongoDB Atlas

## Use {+manual-enc-title+}

.. _qe-fundamentals-manual-encryption-client-enc:

### Create a ClientEncryption Instance

``ClientEncryption`` is an abstraction used across drivers and
`~bin.mongosh` that encapsulates the {+key-vault-long+}
and {+kms-abbr+} operations involved in {+manual-enc+}.

To create a ``ClientEncryption`` instance, specify:

- A ``kmsProviders`` object configured with access to the
  {+kms-abbr+} provider hosting your {+cmk-long+}
- The namespace of your {+key-vault-long+}
- If you use MongoDB Community Server, set the ``bypassQueryAnalysis``
  option to ``True``
- A ``MongoClient`` instance with access to your {+key-vault-long+}

For more ``ClientEncryption`` options, see `qe-reference-mongo-client`. 

.. _qe-fundamentals-manual-encryption-update-operations:

### Encrypt Fields in Read and Write Operations

You must update read and write operations throughout your application
such that your application encrypts fields before performing
read and write operations.

To encrypt fields, use the ``encrypt`` method of your ``ClientEncryption``
instance. Specify the following:

- The value to be encrypted
- The ID of the {+dek-long+}
- The algorithm

  - ``unindexed``: for non-queryable encrypted fields.
  - ``indexed``: supports equality queries. 
  - ``range``: supports range queries.
  - ``string``: supports prefix, suffix, and substring queries.

- The parameters for your chosen algorithm. Explicit encryption doesn't use an
  encryption schema, so you must pass these parameters on every call to
  ``encrypt``, for both read and write operations.
- Read operations must specify a `queryType` that 
  matches the specified algorithm.

> **Note:** 

   The ``indexed``, ``range``, and ``string`` algorithms require an index on
   the server, which is created when you specify the ``encryptedFields``
   option during `db.createCollection()`.

.. _qe-fundamentals-man-enc-algorithm-choice:

### Algorithms and QueryTypes

For write operations, you can specify ``prefix`` and ``suffix`` options in
the same call to index a field for both query types. You can't set
``substring`` alongside ``prefix`` or ``suffix``.

> **Note:** 

   .. include:: /includes/queryable-encryption/prefix-suffix-substring-preview-deprecated.rst

.. _qe-fundamentals-manual-encryption-automatic-decryption:

### Automatic Decryption

To decrypt fields automatically, configure your ``MongoClient`` 
instance as follows:

- Specify a ``kmsProviders`` object
- Specify your {+key-vault-long+}
- If you use MongoDB Community Server, set the ``bypassQueryAnalysis``
  option to ``True``

> **Note:** Automatic Decryption in MongoDB Community Server

   Automatic decryption is available in MongoDB Community Server. 
   Automatic encryption requires MongoDB Enterprise or MongoDB
   Atlas. 

.. _qe-fundamentals-manual-encryption-server-side-schema:

## Server-Side Field Level Encryption Enforcement

`qe-specify-fields-for-encryption` to enforce 
encryption of specific fields in a collection.

If your MongoDB instance enforces the encryption of specific fields, any
client performing {+qe+} with {+manual-enc+} must encrypt those fields
as specified. To learn how to set up server-side {+qe+}
enforcement, see `qe-fundamentals-encrypt-query`.

## Learn More

To learn more about {+key-vault-long+}s, {+dek-long+}s, and {+cmk-long+}s,
see `qe-reference-keys-key-vaults`.

To learn more about {+kms-abbr+} providers and ``kmsProviders`` objects,
see `qe-fundamentals-kms-providers`.
