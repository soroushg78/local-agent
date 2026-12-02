==============================

# getKeyVault() (mongosh method)

.. method:: getKeyVault()

   Returns the ``KeyVault`` object for the current database connection.
   The ``KeyVault`` object supports data encryption key management for
   `{+csfle+}`. 

   :returns:

     The ``KeyVault`` object for current database connection.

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

`getKeyVault()` has the following syntax:

```javascript
keyVault = db.getMongo().getKeyVault();
```

Use the ``KeyVault`` object to access the following data encryption key
management methods:

- `~KeyVault.getKey`
- `~KeyVault.getKeys`
- `~KeyVault.getKeyByAltName`
- `~KeyVault.createKey`
- `~KeyVault.addKeyAlternateName`
- `~KeyVault.removeKeyAlternateName`  
- `~KeyVault.deleteKey`

## Behavior

### Requires Configuring Client-Side Field Level Encryption on Database Connection

The following example uses a :ref:`locally managed key
<qe-fundamentals-kms-providers-local>` for the client-side field level
encryption configuration.

### Unique Partial Index on Key Vault

## Example

The following example uses a :ref:`locally managed key
<qe-fundamentals-kms-providers-local>` for the client-side field level
encryption configuration. 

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

Use the `getKeyVault()` method to retrieve the
key vault object:

```javascript
keyVault = encryptedClient.getKeyVault()
```

For complete documentation on initiating MongoDB connections with
client-side field level encryption enabled, see `Mongo()`.
