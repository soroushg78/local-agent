.. _server-keyvault-rewrap-manydatakey-method:

# KeyVault.rewrapManyDataKey() (mongosh method)

.. method:: KeyVault.rewrapManyDataKey(filter, options)

   Decrypts multiple {+dek-long+}s ({+dek-abbr-no-hover+}) 
   and re-encrypts them with a new {+cmk-long+} ({+cmk-abbr-no-hover+}).
   Use this method to rotate the {+cmk-abbr-no-hover+} that encrypts your
   {+dek-abbr-no-hover+}s. To learn more about {+cmk-abbr-no-hover+}s
   and {+dek-abbr-no-hover+}s, see :ref:`<qe-reference-keys-key-vaults>`.

   You specify a {+cmk-abbr-no-hover+} through the ``masterKey`` parameter.
   If you do not include a ``masterKey`` argument, the method decrypts
   and encrypts each {+dek-abbr-no-hover+} with the {+cmk-abbr-no-hover+}
   referenced in that {+dek-abbr-no-hover+}'s metadata. To learn more about
   the metadata of {+dek-abbr-no-hover+}s, see
   :ref:`<csfle-reference-decryption-metadata>`.

   :returns:
  
     A `BulkWriteResult` object
     that reports how many data keys were affected.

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

## Compatibility

This command is available in deployments hosted in the following
environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

   
``KeyVault.rewrapManyDataKey`` has the following syntax:

  let keyVault = db.getMongo().getKeyVault()
  
  keyVault.rewrapManyDataKey(
    <filter>,
    <options>
  )

  :header-rows: 1
  :widths: 20 20 80

  * - Parameter

    - Type

    - Description

  * - ``filter``
    
    - `query filter document` 

    - The query filter for the keyvault collection
    
  * - ``options``
    
    - document

    - 
      This document has two fields:

      - ``provider``: A :ref:`KMS provider 
        <qe-fundamentals-kms-providers>` (AWS KMS, Azure Key Vault, 
        GCP KMS, the local provider, or KMIP)
      - ``masterKey``: A KMS-specific key used to encrypt the new 
        data key

## Behavior

This operation is not atomic and should not be run in parallel with 
other key management operations.

### Requires Configuring Client-Side Field Level Encryption on Database Connection

## Example

These examples allow you to rapidly evaluate client-side field level 
encryption. For specific examples using each supported 
:abbr:`KMS (Key Management Service)` provider, see
`field-level-encryption-data-key-manage`.

.. procedure::
   :style: normal

   .. step:: Start mongosh

      Start the ``mongosh`` client.
    
      .. code-block:: bash

         mongosh --nodb

   .. step:: Generate Your Key

      To configure client-side field level encryption for a locally 
      managed key, generate a base64-encoded 96-byte string with no line 
      breaks.

      .. code-block:: javascript

         const TEST_LOCAL_KEY = require("crypto").randomBytes(96).toString("base64")

   .. step:: Create the Client-Side Field Level Encryption Options
   
      Create the client-side field level encryption options using the
      generated local key string:

      .. code-block:: javascript
         :emphasize-lines: 5

          let autoEncryptionOpts = {
            "keyVaultNamespace" : "encryption.__dataKeys",
            "kmsProviders" : {
              "local" : {
                "key" : BinData(0, TEST_LOCAL_KEY)
              }
            }
          }

   .. step:: Create Your Encrypted Client

      Use the `Mongo()` constructor with the client-side field level 
      encryption options configured to create a database connection. Replace 
      the ``mongodb://myMongo.example.net`` URI with the :ref:`connection 
      string URI <mongodb-uri>` of the target cluster.

      .. code-block:: javascript
         :emphasize-lines: 2
          
         encryptedClient = Mongo( 
           "mongodb://myMongo.example.net:27017/?replSetName=myMongo", 
            autoEncryptionOpts
         )

Retrieve the `KeyVault` object and use the
`KeyVault.rewrapManyDataKey` method to rewrap the existing
keys in a new ``masterKey``. If no new ``masterKey`` is given, each
data key retains its respective current ``masterKey``. 

Rewrap Data Keys with the Current masterKey

The following example shows how you can rewrap each data key with its 
respective current ``masterKey``:

```javascript
let keyVault = mongo.getKeyVault()

keyVault.rewrapManyDataKey()
```

### Rewrap Data Keys with a New masterKey

The following example shows how you can rewrap each data key with a new ``masterKey``:

```javascript
let keyVault = mongo.getKeyVault()

keyVault.rewrapManyDataKey({}, {
  provider: 'aws',
  masterKey: {
    region: 'us-east-2',
    key: 'arn:aws:kms:us-east-2:...'
  }
})
```

### Rewrap Data Keys That Have Not Been Rewrapped Recently

The following example shows how to rewrap data keys that have not
been rewrapped in the previous thirty days.

```javascript
let keyVault = mongo.getKeyVault()

const thirtyDaysAgo = new Date(Date.now() - 30 * 24 * 60 * 60 * 1000);

keyVault.rewrapManyDataKey({ updateDate: { $lt: thirtyDaysAgo } });
```

### Output

`KeyVault.rewrapManyDataKey()` returns a ``BulkWriteResult``
object detailing how many data keys were affected:

```json
{
  bulkWriteResult: BulkWriteResult {
    result: {
      ok: 1,
      writeErrors: [],
      writeConcernErrors: [],
      insertedIds: [],
      nInserted: 0,
      nUpserted: 0,
      nMatched: 3,
      nModified: 3,
      nRemoved: 0,
      upserted: [],
      opTime: { ts: Timestamp({ t: 1655840760, i: 3 }), t: 23 }
    }
  }
}
```
