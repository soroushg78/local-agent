.. _keyvault-deletekey-method:

# KeyVault.deleteKey() (mongosh method)

.. method:: KeyVault.deleteKey(UUID)

   Deletes a data encryption key with the specified UUID from the key
   vault associated to the database connection.

   `~KeyVault.deleteKey()` has the following syntax:

   .. code-block:: none

      keyVault = db.getMongo().getKeyVault()
      
      keyVault.deleteKey(UUID("<UUID String>"))

   The :abbr:`UUID (Universally unique identifier)` is a BSON 
   :bsontype:`binary data <Binary>` object with subtype ``4``.

   :returns: A document indicating the number of deleted keys.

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

## Behavior

### Requires Configuring Client-Side Field Level Encryption on Database Connection

## Example

The following example is intended for rapid evaluation of
client-side field level encryption. For specific examples of using
`KeyVault.deleteKey()` with each supported
:abbr:`KMS (Key Management Service)` provider, see
`field-level-encryption-data-key-delete`.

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

Retrieve the `KeyVault` object and
use the `KeyVault.deleteKey()` method to 
delete the data encryption key with matching ``UUID``:

```javascript
keyVault = encryptedClient.getKeyVault()
keyVault.deleteKey(UUID("b4b41b33-5c97-412e-a02b-743498346079"))
```

If successful, `~KeyVault.deleteKey()` returns output similar to
the following:

```json
{ "acknowledged" : true, "deletedCount" : 1 }
```

.. seealso::

   `field-level-encryption-data-key-delete`
