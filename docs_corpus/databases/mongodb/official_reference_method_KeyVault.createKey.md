.. _keyvault-createkey-method:

# KeyVault.createKey() (mongosh method)

.. method:: KeyVault.createKey(keyManagementService, customerMasterKey, ["keyAltName"])

   Adds a data encryption key to the key vault associated to the
   database connection. :ref:`{+csfle+}
   <manual-csfle-feature>` uses data encryption keys for supporting
   encryption and decryption of field values.

   :returns:
  
     The ``UUID`` unique identifier of the created data encryption
     key.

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

`~KeyVault.createKey()` has the following syntax:

  keyVault = db.getMongo().getKeyVault()
  
  keyVault.createKey(
    keyManagementService,
    customerMasterKey,
    [ "keyAltName" ]
  )

  :header-rows: 1
  :widths: 20 20 80

  * - Parameter

    - Type

    - Description

  * - ``keyManagementService``
    
    - string

    - *Required* 
      
      The :ref:`Key Management Service (KMS)
      <qe-fundamentals-kms-providers>` to use for retrieving the
      Customer Master Key (CMK). Accepts the following parameters:

      - ``aws`` for :ref:`Amazon Web Services KMS
        <qe-fundamentals-kms-providers-aws>`. Requires specifying a
        Customer Master Key (CMK) string for ``customerMasterKey``.

      - ``azure`` for :ref:`Azure Key Vault
        <qe-fundamentals-kms-providers-azure>`. Requires
        specifying a Customer Master Key (CMK) document for
        ``customerMasterKey``.

        .. versionadded:: 5.0

      - ``gcp`` for :ref:`Google Cloud Platform KMS
        <qe-fundamentals-kms-providers-gcp>`. Requires specifying a
        Customer Master Key (CMK) document for
        ``customerMasterKey``.

        .. versionadded:: 5.0

      - ``local`` for a :ref:`locally managed key
        <qe-fundamentals-kms-providers-local>`.

      If the `database connection` was not 
      configured with the specified KMS, data encryption key
      creation fails.

  * - ``customerMasterKey``
    
    - string or document

    - The Customer Master Key (CMK) to use for encrypting the data
      encryption key. Required if ``keyManagementService`` is
      ``aws``, ``azure``, or ``gcp``.

      Provide the CMK as follows depending on your KMS provider:

      - For the :ref:`Amazon Web Services KMS
        <qe-fundamentals-kms-providers-aws>`, specify the full
        `Amazon Resource Name (ARN)
        <https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html>`__
        of the master key as a single string.

      - For the :ref:`Azure Key Vault
        <qe-fundamentals-kms-providers-azure>` KMS, specify a
        document containing the following key value pairs:

        - ``keyName`` - The `Azure Key Vault Name
          <https://docs.microsoft.com/en-us/azure/key-vault/general/about-keys-secrets-certificates#vault-name-and-object-name>`__
        - ``keyVaultEndpoint`` - The DNS name of the Azure Key Vault
          to use
        - ``keyVersion`` - Optional. The version of the key
          specified in ``keyName``, if applicable

        .. versionadded:: 5.0

      - For the :ref:`Google Cloud Platform KMS
        <qe-fundamentals-kms-providers-gcp>`, specify a
        document containing the following key value pairs:

        - ``projectId`` - The GCP project name
        - ``location`` - The location of the KMS keyring
        - ``keyRing`` - The name of the KMS keyring (often 'global')
        - ``keyName`` - The name of the key to use
        - ``keyVersion`` - Optional. The version of the key
          specified in ``keyName``, if applicable

        .. versionadded:: 5.0

      `~KeyVault.createKey()` requests
      that the KMS encrypt the data encryption key material
      using the specified CMK. If the CMK does not exist *or* if the
      `{+auto-encrypt-options+}` configuration
      does not have sufficient privileges to use the CMK,
      `~KeyVault.createKey()` returns an error.

      This parameter has no effect if ``keyManagementService`` is ``local`` 
      and can be safely omitted. 

  * - ``keyAltName``
    - array of strings
    - *Optional*
    
      The alternative name for the data encryption key. Use
      ``keyAltName`` to improve findability of a specific data
      encryption key, or as an analog to a comment. 
      
      The `getKeyVault()` method automatically creates a
      `unique index`  on the
      ``keyAltNames`` field with a :ref:`partial index
      <index-type-partial>` filter for only documents where
      ``keyAltNames`` exists.

  * - ``options``
    - document
    - *Optional*
    
      A document that specifies options for the new key.
      ``options`` has the following fields:

      - ``masterKey``: the new master key to encrypt data.
      - ``keyAltNames``: an array of alternate names, one per 
        master key.
      - ``keyMaterial``: bindata used to create the key.

## Behavior

### Requires Configuring Client-Side Field Level Encryption on Database Connection

## Example

The following example is intended for rapid evaluation of
client-side field level encryption. For specific examples of using
`KeyVault.createKey()` with each supported
:abbr:`KMS (Key Management Service)` provider, see
`Create a Data Key`.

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

Retrieve the `keyVault` object and
use the `KeyVault.createKey()` method to 
create a new data encryption key using the locally managed key:

```javascript
keyVault = encryptedClient.getKeyVault()
keyVault.createKey("local", ["data-encryption-key"])
```

If successful, `~KeyVault.createKey()` returns the ``UUID`` of
the new data encryption key. To retrieve the new data encryption
key document from the key vault, either:

- Use `~KeyVault.getKey()` to retrieve the created key by
  ``UUID``.

  *-or-*

- Use `~KeyVault.getKeyByAltName()` to retrieve the key by its 
  alternate name.
