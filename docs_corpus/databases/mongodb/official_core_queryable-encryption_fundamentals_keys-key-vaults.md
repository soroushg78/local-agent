.. _qe-reference-keys-key-vaults:

# Encryption Keys and Key Vaults

## Overview

In this guide, you can learn details about the following components of
{+in-use-encryption+}:

- {+dek-long+}s ({+dek-abbr+})s
- {+cmk-long+}s ({+cmk-abbr+})s
- {+key-vault-long+}s
- {+kms-long+} ({+kms-abbr+})

To view step by step guides demonstrating how to use the preceding
components to set up a {+qe+} or {+csfle+} enabled client, see the
following resources:

- `{+qe+} Quick Start` 
- :ref:`{+qe+} Automatic Encryption Tutorial
  <qe-tutorial-automatic-encryption>`
- `{+csfle-abbrev+} Quick Start`
- `{+csfle-abbrev+} Automatic Encryption Tutorial`

## Data Encryption Keys and the Customer Master Key

In-use encryption uses a multi-level key hierarchy to protect your data,
often called ":term:`envelope encryption`" or "wrapping keys".

A {+cmk-long+} ({+cmk-abbr+}), sometimes called a
{+kms-long+} ({+kms-abbr+}) key, is the top-level key you create in your
customer provisioned key provider, such as a cloud KMS. The {+cmk-abbr+}
encrypts {+dek-long+}s ({+dek-abbr+}), which in turn encrypt the fields
in your documents. Without access to a {+cmk-abbr+}, your client 
application cannot decrypt the associated DEKs.

MongoDB stores DEKs, encrypted with your {+cmk-abbr+}, in the
{+key-vault-long+} as BSON documents. MongoDB can never decrypt the DEKs, as key management is
client-side and customer controlled.

If you delete a {+dek-abbr+}, all fields encrypted with that
{+dek-abbr+} become permanently unreadable. If you delete a {+cmk-abbr+}, all fields encrypted with a {+dek-abbr+}
using that {+cmk-abbr+} become permanently unreadable.

> **Note:** 

   The {+cmk-long+} is the most sensitive key in {+qe+}. If your
   {+cmk-abbr+} is compromised, all of your encrypted data can be
   decrypted. Use a remote {+kms-long+} to store your {+cmk-abbr+}.

> **Note:** Use a Remote Key Management Service Provider

   Store your {+cmk-long+} on a remote {+kms-long+} ({+kms-abbr+}).

   To learn more about why you should use a remote {+kms-abbr+}, see
   `qe-reasons-to-use-remote-kms`.

   To view a list of all supported {+kms-abbr+} providers, see the
   `qe-fundamentals-kms-providers` page.

.. _qe-key-rotation:

### Key Rotation

You rotate your {+cmk-abbr+} either manually or automatically on your
provisioned key provider. MongoDB has no visibility into this process.
Once you rotate the {+cmk-abbr+}, MongoDB uses it to wrap all new DEKs.
It does not re-wrap existing encrypted DEKs. These are still wrapped 
with the prior {+cmk-abbr+}.

To rotate some or all of the encrypted DEKs in your key vault, use
the `KeyVault.rewrapManyDataKey()` method. It seamlessly
re-wraps keys with the new {+cmk-abbr+} specified, without interrupting
your application. The DEKs themselves are left unchanged after 
re-wrapping them with the new {+cmk-abbr+}.

To learn how to rotate keys for {+qe+}, see :ref:`Rotate Encryption
Keys <qe-fundamentals-manage-keys>`. To learn how to rotate keys for
{+csfle-abbrev+}, see :ref:`Rotate Encryption Keys Using Mongo Shell
<csfle_fundamentals_rotate_keys>`.

.. _qe-reference-key-vault:

## {+key-vault-long-title+}s

Your {+key-vault-long+} is the MongoDB collection you use to store 
encrypted {+dek-long+} ({+dek-abbr+}) documents. {+dek-abbr+} documents
are BSON documents that contain DEKs and have the following structure:

.. dek structure from: https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#example-data-key-document

includes/dek_document.json
   :language: json

You create your {+key-vault-long+} as you would a standard MongoDB
collection. Your {+key-vault-long+} must have a
`unique index` on the ``keyAltNames`` field,
meaning these values must be unique. To check if the index exists,
run the `listIndexes` command against the
{+key-vault-long+}:

```javascript
.. input::
   :language: json
   :linenos:

   db.runCommand({
      listIndexes: "__keyVault",
   });

.. output::
   :linenos:

   {
      cursor: {
         id: Long("0"),
         ns: 'encryption.__keyVault',
         firstBatch: [ 
            { v: 2, key: { _id: 1 }, name: '_id_' } 
            ]
      },
      ok: 1,
   }
```

If the unique index does not exist, your application must create it
before performing {+dek-abbr+} management.

To learn how to create a MongoDB collection,
see `Databases and Collections`.

> **Note:** mongosh Feature

   The `~bin.mongosh` method
   `KeyVault.createKey()` automatically creates a
   unique index on the ``keyAltNames`` field if one does not exist.

To view diagrams detailing how your {+dek-abbr+}, {+cmk-abbr+}, and {+key-vault-long+} interact
in all supported {+kms-abbr+} provider architectures, see
`qe-fundamentals-kms-providers`.

### {+key-vault-long+} Name

You may use any non-admin :term:`namespace` to store your
{+key-vault-long+}. By convention, the examples throughout this
documentation use the  ``encryption.__keyVault`` :term:`namespace`.

> **Note:** 

   Do not use the ``admin`` database to store encryption-related
   collections. If you use the admin database for this collection, your 
   MongoDB client may not be able to access or decrypt your data due to 
   lack of permissions.

### Permissions

Applications with :authrole:`read` access to the {+key-vault-long+} can
retrieve encrypted {+dek-long+} ({+dek-abbr+})s by querying the
collection. However, only applications with access to the {+cmk-long+}
({+cmk-abbr+}) used to encrypt a {+dek-abbr+} can use that {+dek-abbr+}
for encryption or decryption. You must grant your application access to
both the {+key-vault-long+}  and your {+cmk-abbr+} to encrypt and 
decrypt documents with a {+dek-abbr+}.

To learn how to grant access to a MongoDB collection, see
:manual:`Manage Users and Roles </tutorial/manage-users-and-roles/>`
in the MongoDB manual.

To learn how to grant your application access to your {+cmk-long+}, see the
:ref:`{+qe+} Automatic Encryption Tutorial
<qe-tutorial-automatic-encryption>` or :ref:`{+csfle-abbrev+}
Automatic Encryption Tutorial <csfle-tutorial-automatic-encryption>`.

### Key Vault Cluster

By default, MongoDB stores the {+key-vault-long+} on the cluster that
hosts your data. MongoDB also supports hosting the {+key-vault-long+}
on a different MongoDB deployment. Applications must have access to
both clusters to perform {+qe+} operations.

To protect your {+dek-abbr-no-hover+}s, host your {+key-vault-long+}
on a separate MongoDB deployment. Apply tighter security to that
deployment than to the cluster that hosts your data. This additional
control helps prevent unapproved changes to your {+key-vault-long+}
documents, such as changes to the KMS endpoint configuration.

To specify the cluster that hosts your {+key-vault-long+}, use the
``keyVaultClient`` field of your client's ``MongoClient`` object.
To learn more about the specific configuration options in your
client's ``MongoClient`` object, see the :ref:`MongoClient Options for
{+qe+} <qe-reference-mongo-client>` or :ref:`MongoClient Options for
{+csfle-abbrev+} <csfle-reference-mongo-client>`.

### Update a {+key-vault-long-title+}

To add a {+dek-abbr+} to your {+key-vault-long+}, use the ``createKey`` method of a
``ClientEncryption`` object.

To delete or update a {+dek-abbr+}, use one of the following mechanisms:

- The ``rewrapManyDataKey`` method
- Standard `CRUD` operations 

To learn more about the ``rewrapManyDataKey`` method, see the documentation
of the method for your client or driver:

- `MongoDB Shell`
- `{+pymongo+} <{+pymongo-api-docs+}/pymongo/encryption.html#pymongo.encryption.ClientEncryption.rewrap_many_data_key>`__
- `{+node-driver-full+} <{+node-libmongocrypt-binding-docs+}/node#RewrapManyDataKeyResult>`__
- `{+csharp-driver-full+} <{+csharp-api-docs+}/MongoDB.Driver.Encryption/MongoDB.Driver.Encryption.ClientEncryption.RewrapManyDataKey.html>`__
- `{+java-driver-full+} <{+java-api-docs+}/driver-sync/com/mongodb/client/vault/ClientEncryption.html#rewrapManyDataKey(org.bson.conversions.Bson)>`__
- `{+go-driver-full+} <{+go-api-docs+}/mongo#ClientEncryption.RewrapManyDataKey>`__

> **Note:** mongosh Specific Features

   `~bin.mongosh` provides the following additional
   methods for working with your {+key-vault-long+}:

   - `getKeyVault()`
   - `KeyVault.getKey()`
   - `KeyVault.getKeys()`
   - `KeyVault.getKeyByAltName()`
   - `KeyVault.createKey()`
   - `KeyVault.rewrapManyDataKey()`
   - `KeyVault.addKeyAlternateName()`
   - `KeyVault.removeKeyAlternateName()`

To view a tutorial that shows how to create a {+dek-long+}, see
the `{+qe+} Quick Start` or the
`{+csfle-abbrev+} Quick Start`.

.. toctree::
   :titlesonly:

   KMS Providers </core/queryable-encryption/fundamentals/kms-providers>
