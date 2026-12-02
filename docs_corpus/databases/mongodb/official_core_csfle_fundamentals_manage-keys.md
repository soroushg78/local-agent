.. _field-level-encryption-data-key-manage:
.. _csfle-fundamentals-manage-keys:

# Encryption Key Management

In this guide, you can learn how to manage your encryption keys with a
{+kms-long+} ({+kms-abbr+}) in your {+csfle+} ({+csfle-abbrev+})-enabled
application.

## Encryption Components

MongoDB uses the following components to perform {+csfle+}:

- {+dek-long+}s ({+dek-abbr+})s
- {+cmk-long+}s ({+cmk-abbr+})s
- {+key-vault-long+}s
- {+kms-long+} ({+kms-abbr+})

To learn more about keys and key vaults, see
`qe-reference-keys-key-vaults`.

## Supported Key Management Services

{+csfle+} supports the following {+kms-long+} providers:

- {+aws-long+} KMS
- {+azure-kv+}
- {+gcp-kms-abbr+}
- Any KMIP Compliant {+kms-long+}
- Local Key Provider

The default KMIP protocol version is 1.2. You can configure MongoDB to
use KMIP version 1.0 or 1.1 in the MongoDB server :ref:`configuration
file <configuration-options>`.

To learn more about these providers, including diagrams that show how
your application uses them to perform {+csfle+}, see
`qe-fundamentals-kms-providers`.

## Manage a {+dek-long+}'s Alternate Name

You can assign a {+dek-long+} alternate names to make the
key easier to reference. Assigning alternate names allows you to perform
the following actions:

- Reference a {+dek-abbr+} by different means than the ``_id`` field.

- Dynamically assign DEKs at runtime.

### Create a {+dek-long+} with an Alternate Name

> **Note:** Prerequisite

   Prior to adding a new key alternate name, you must create a partial
   unique index on the ``keyAltNames`` field. This index should have a 
   ``partialFilterExpression`` for documents where ``keyAltNames`` exists.
   
   {+csfle+} depends on server-enforced uniqueness of key alternate names.

   To learn how to create a partial index, refer to `index-type-partial`.

The following example creates a {+dek-long+} with an alternate name.
Select the tab that corresponds to your driver language:

.. TODO: Need tech review for all driver examples

.. composable-tutorial::
   :options: language-no-dependencies
   :defaults: python

   .. selected-content::
      :selections: python

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names.py
         :dedent:
         :language: python

   .. selected-content::
      :selections: java-sync

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names.java
         :dedent:
         :language: java

   .. selected-content::
      :selections: nodejs

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names.js
         :dedent:
         :language: javascript

   .. selected-content::
      :selections: csharp

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names.cs
         :dedent:
         :language: csharp

   .. selected-content::
      :selections: go

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names.go
         :dedent:
         :language: go

   .. selected-content::
      :selections: shell

      .. literalinclude:: /includes/fundamentals/manage-keys/key-alt-names-shell.js
         :dedent:
         :language: javascript

To learn more about ``dataKeyOpts`` and ``kmsProviders`` objects, see
`qe-fundamentals-kms-providers`.

.. _key_alt_names:

### Use Key Alternate Names in an Automatic Encryption Schema

Encryption schemas contain user-specified rules that identify which
fields must be encrypted and how to encrypt those fields. In your
encryption rules, you can specify alternate key names name for the
{+dek-long+} which encrypts your field.

You must refer to a key alternate name with a :term:`JSON pointer`. Use
JSON pointers to reference a field in your query or update document
which contains the value of your key alternate name.

> **Note:** Cannot Use Alternate Name for Deterministically Encrypted Field

   You cannot reference a {+dek-abbr+} by it's alternate name when
   encrypting a field with the :ref:`deterministic encryption algorithm
   <csfle-deterministic-encryption>`. To encrypt your field
   deterministically, you must specify the ``_id`` of the key you would
   like to use to encrypt your field.
   
.. _csfle-reference-key-alt-name-in-schema:

### Reference Key Alternate Name in an Encryption Schema

Consider the following encryption schema which encrypts the ``salary``
field:

```json
{
  "<database>.<collection>": {
    "bsonType": "object",
    "properties": {
      "salary": {
        "encrypt": {
          "bsonType": "int",
          "keyId": "/fieldWithAltName",
          "algorithm": "AEAD_AES_256_CBC_HMAC_SHA_512-Random"
        }
      }
    }
  }
}
```

The schema's ``keyId`` field contains a JSON pointer to reference the
``fieldWithAltName`` field within the documents being encrypted.

The following document's ``fieldWithAltName`` value is ``my-alt-name``:

```json
{
  "name": "Jon Doe",
  "salary": 45000,
  "fieldWithAltName": "my-alt-name"
}
```

The ``salary`` field is encrypted by the {+dek-abbr+} that has the
alternate name ``my-alt-name``.

.. _csfle-alt-names-dynamic-keys:

### Dynamically Assign Keys at Runtime

You can use alternate key names to dynamically set the {+dek-long+} for
a field at runtime. Use this functionality to encrypt individual
documents with different DEKs using the same encryption schema.

For example, consider the following documents:

```json
{
    "name": "Jon Doe",
    "salary": 45000,
    "fieldWithAltName": "my-alt-name"
},
{
    "name": "Jane Smith",
    "salary": 70000,
    "fieldWithAltName": "my-other-alt-name"
}
```

You insert the preceding documents using a {+csfle-abbrev+}-enabled
client configured with the encryption schema from the :ref:`previous
example <csfle-reference-key-alt-name-in-schema>`.

In the encryption schema, the ``salary.encrypt.keyId`` field contains a
JSON pointer to the ``fieldWithAltName`` field of the inserted document.
As a result, the ``salary`` fields in the two example documents are
each encrypted using a {+dek-abbr+} specific to the individual
document. The keys are assigned dynamically at runtime.

.. _csfle_fundamentals_rotate_keys:
.. _csfle-rotate-keys-mongo-shell:

## Procedure: Rotate Encryption Keys Using Mongo Shell

With version 1.5 and later of the Mongo Shell, you can rotate encryption keys 
using the ``rewrapManyDataKey`` method. The ``rewrapManyDataKey`` method 
automatically decrypts multiple data keys and re-encrypts them using a specified 
{+cmk-long+}. It then updates the rotated keys in the key vault collection.
This method allows you to rotate encryption keys based on two optional arguments:

- A filter used to specify which keys to rotate. If no data key matches
  the given filter, no keys are rotated. Omit the filter to rotate all keys 
  in your key vault collection.

- An object that represents a new {+cmk-abbr+}. Omit this object to rotate
  the data keys using their current CMKs.

The ``rewrapManyDataKey`` uses the following syntax:

```json
keyVault = db.getKeyVault()

keyVault.rewrapManyDataKey(
   { 
      "<Your custom filter>" 
   },
   {
      provider: "<KMS provider>",
      masterKey: {
         "<dataKeyOpts Key>" : "<dataKeyOpts Value>"
      }
   }
)
```

To learn more about the ``dataKeyOpts`` object for your KMS provider, see 
`qe-fundamentals-kms-providers-supported-kms`.

> **Note:** 

   Before you rotate encryption keys, back up your
   {+key-vault-long+}. If you lose access to your {+dek-long+}s,
   you lose all data encrypted with them. To learn how to back up a
   collection, see `manual-tutorial-backup-and-restore`.
   
   As you rotate keys, confirm that they aren't used to encrypt any
   other keys or data before deleting them. Keep your previous
   CMK enabled on your KMS until you rewrap every
   DEK that uses it. Deleting a DEK, or a
   CMK that still encrypts DEKs, makes every field
   encrypted with those keys permanently unreadable.

.. _field-level-encryption-data-key-delete:

## Delete a {+dek-long+}

You can delete a {+dek-long+} from your {+key-vault-long+} using standard CRUD
`delete operations`. If you delete a {+dek-abbr+}, all fields encrypted with that
{+dek-abbr+} become permanently unreadable.

> **Note:** MongoDB Shell Specific Feature
   
   The MongoDB shell allows you to delete a {+dek-abbr+} by ``UUID`` using
   the ``keyVault.deleteKey()`` method as follows:

   .. code-block:: none

      keyVault = db.getKeyVault()
      keyVault.deleteKey(UUID("<UUID String>"))

To learn more about {+key-vault-long+}s see `qe-reference-keys-key-vaults`.

## Learn More

For tutorials detailing how to set up a {+csfle-abbrev+}-enabled
application with each of the supported {+kms-abbr+} providers, see the
following pages:

- `csfle-tutorial-automatic-aws`
- `csfle-tutorial-automatic-azure`
- `csfle-tutorial-automatic-gcp`
- `csfle-tutorial-automatic-kmip`

To view additional examples of encryption schemas, see
`csfle-reference-encryption-schemas`.
