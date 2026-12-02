===========================================

# ClientEncryption.encrypt() (mongosh method)

.. method:: ClientEncryption.encrypt(keyId, value, algorithm or encOptions)

   `ClientEncryption.encrypt` encrypts the ``value`` using the
   specified ``keyId`` and the algorithm specified by ``algorithm`` or 
   ``encOptions``. `~ClientEncryption.encrypt` supports explicit 
   (manual) encryption of field values.

   :returns:
  
     A :bsontype:`binary data <Binary>`  object with
     `subtype 6 <https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/subtype6.rst>`_.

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

```javascript
clientEncryption = db.getMongo().getClientEncryption()
  
clientEncryption.encrypt(
  keyId,
  value,
  algorithm or encOptions,
)
```

## Behavior

The `~bin.mongosh` client-side field level and queryable 
encryption methods require a database connection configured for 
client-side encryption. If the current database connection was not 
initiated with client-side field level encryption enabled, either:

- Use the `Mongo()` constructor from the ``mongosh``
  to establish a connection with the required client-side field
  level encryption options. The ``Mongo()`` method supports the
  following Key Management Service (KMS) providers for Customer
  Master Key (CMK) management:

  - `Amazon Web Services KMS`
  - `Azure Key Vault`
  - `Google Cloud Platform KMS`
  - `Locally Managed Key`

*or*

- Use the ``mongosh`` :ref:`command line options
  <mongosh-client-side-field-level-encryption-options>` to establish a
  connection with the required options. The command line options only
  support the :ref:`Amazon Web Services KMS
  <qe-fundamentals-kms-providers-aws>` provider for CMK management. 

.. _encrypt-bson-types:

### Unsupported BSON Types

You cannot use `~ClientEncryption.encrypt()` 
to encrypt values with the following BSON types:

- ``minKey``
- ``maxKey``
- ``null``
- ``undefined``

If encrypting a field using
``AEAD_AES_256_CBC_HMAC_SHA_512-Deterministic``,
`~ClientEncryption.encrypt()` does *not* support the following
BSON types:

- ``double``
- ``decimal128``
- ``bool``
- ``object``
- ``array``

## Examples

.. _set-csfle-algorithm:

### Client-Side Field Level Encryption

The following example uses a locally managed KMS for the client-side
field level encryption configuration.

.. procedure::
   :style: normal

   .. step:: Create Your Encrypted Connection

      .. include:: /includes/csfle-connection-boilerplate-example-2.rst

   .. step:: Encrypt Your Data

      Retrieve the `ClientEncryption` object
      and use the `ClientEncryption.encrypt()` method to encrypt
      a value using a specific data encryption key ``UUID`` and 
      `encryption algorithm`:

      .. code-block:: javascript

         clientEncryption = encryptedClient.getClientEncryption();

         clientEncryption.encrypt(
           UUID("64e2d87d-f168-493c-bbdf-a394535a2cb9"), 
           "123-45-6789", 
           "AEAD_AES_256_CBC_HMAC_SHA_512-Random"
         )

      You can also specify the algorithm using a document with an
      ``algorithm`` field:

      .. code-block:: javascript

         clientEncryption = encryptedClient.getClientEncryption();

         clientEncryption.encrypt(
           UUID("64e2d87d-f168-493c-bbdf-a394535a2cb9"), 
           "123-45-6789", 
           { algorithm: "AEAD_AES_256_CBC_HMAC_SHA_512-Random" }
         )

### Example Results

If successful, `~ClientEncryption.encrypt` returns the encrypted 
value:

```javascript
BinData(6,"AmTi2H3xaEk8u9+jlFNaLLkC3Q/+kmwDbbWrq+h9nuv9W+u7A5a0UnpULBNZH+Q21fAztPpU09wpKPrju9dKfpN1Afpj1/ZhFcH6LYZOWSBBOAuUNjPLxMNSYOOuITuuYWo=")
```

For complete documentation on initiating MongoDB connections with
client-side field level encryption enabled, see `Mongo()`.

.. _set-qe-algorithm:

### Queryable Encryption

The following example uses a locally managed KMS for the 
Queryable Encryption configuration.

.. procedure::
   :style: normal

   .. step:: Create Your Encrypted Connection

      .. include:: /includes/qe-connection-boilerplate.rst

   .. step:: Encrypt Your Data

      Retrieve the `ClientEncryption` object
      and use the `ClientEncryption.encrypt()` method to encrypt
      a value using a specific data encryption key ``UUID`` and 
      `encryption algorithm`:

      .. code-block:: javascript

         const eDB = "encrypted"
         const eKV = "__keyVault"

         const clientEncryption = encryptedClient.getClientEncryption();
         const keyVaultClient = Mongo().getDB(eDB).getCollection(eKV)

         const dek = keyVaultClient.findOne({ keyAltNames: "dataKey1" })

         clientEncryption.encrypt(
           dek._id,
           "123-45-6789", 
           "Unindexed"
         )

      You can also specify the algorithm using a document containing the
      fields:

      - ``algorithm``
      - ``queryType``
      - ``contentionFactor``

      .. code-block:: javascript

         const eDB = "encrypted"
         const eKV = "__keyVault"

         const clientEncryption = encryptedClient.getClientEncryption();
         const keyVaultClient = Mongo().getDB(eDB).getCollection(eKV)

         const dek = keyVaultClient.findOne({ keyAltNames: "dataKey1" })

         clientEncryption.encrypt(
           dek._id,
           "123-45-6789", 
           { 
             algorithm: "Indexed", 
             queryType: "equality", 
             contentionFactor: 8
           }
         )

### Example Results

If successful, `~ClientEncryption.encrypt` returns the encrypted 
value:

```javascript
Binary(Buffer.from("05b100000005640020000000005ab3581a43e39a8e855b1ac87013e841735c09d19ae86535eea718dd56122ba50573002000000000703d2cba9832d90436c6c92eb232aa5b968cdcd7a3138570bc87ef0a9eb3a0e905630020000000009cb61df010b1bb54670a5ad979f25f4c48889059dfd8920782cf03dd27d1a50b05650020000000003f5acea703ea357d3eea4c6a5b19139a580089341424a247839fd4d5cf0d312a12636d00040000000000000000", "hex"), 6)
```

## Learn More

For complete documentation on initiating MongoDB connections with
client-side field level encryption enabled, see `Mongo()`.
