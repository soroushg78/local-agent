===========================================

# ClientEncryption.decrypt() (mongosh method)

.. method:: ClientEncryption.decrypt(encryptedValue)

   `ClientEncryption.decrypt` decrypts the ``encryptionValue`` *if*
   the current database connection was configured with access to the Key
   Management Service (KMS) and key vault used to encrypt ``encryptionValue``.

   :returns: The decrypted value.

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

``ClientEncryption.decrypt`` has the following syntax:

```javascript
clientEncryption = db.getMongo().getClientEncryption()

clientEncryption.decrypt(encryptedValue)
```

The ``encryptedValue`` *must* be a :bsontype:`binary data <Binary>` object 
with `subtype 6 <https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/subtype6.rst>`_
created using client-side field level encryption.

## Behavior

Read operations issued from a database connection `configured`
with access to the correct Key Management Service (KMS) and Key Vault can
automatically decrypt field values encrypted using
`ClientEncryption.encrypt()`. Clients only need to use
`~ClientEncryption.decrypt()` to decrypt :bsontype:`Binary` subtype 6 
values not stored within a document field.

### Enable Client-Side Field Level Encryption on Database Connection

## Example

The following example uses a locally managed KMS for the client-side
field level encryption configuration.

.. procedure::
   :style: normal

   .. step:: Create Your Encrypted Connection

      .. include:: /includes/csfle-connection-boilerplate-example-2.rst

   .. step:: Decrypt Your Data

      Retrieve the `ClientEncryption` object
      and use the `ClientEncryption.decrypt()` method to decrypt
      a value encrypted by `ClientEncryption.encrypt()`.

      .. code-block:: javascript

         clientEncryption = encryptedClient.getClientEncryption();

         clientEncryption.decrypt(BinData(6,"AmTi2H3xaEk8u9+jlFNaLLkC3Q/+kmwDbbWrq+h9nuv9W+u7A5a0UnpULBNZH+Q21fAztPpU09wpKPrju9dKfpN1Afpj1/ZhFcH6LYZOWSBBOAuUNjPLxMNSYOOuITuuYWo="))

### Example Results

If successful, `~ClientEncryption.decrypt()` returns the
decrypted value:

```javascript
"123-45-6789"
```

## Learn More

For complete documentation on initiating MongoDB connections with
client-side field level encryption enabled, see `Mongo()`.
