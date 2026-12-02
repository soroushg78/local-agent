=================================================

# db.createEncryptedCollection() (mongosh method)

.. versionadded:: 7.0

.. method:: db.createEncryptedCollection(collName, options)

   ``db.createEncryptedCollection()`` creates an encrypted collection
   specified by ``collName`` on the current database.

   This method is a wrapper around
   `ClientEncryption.createEncryptedCollection()` that
   automatically creates data keys if ``encryptedFields.fields[*].keyId``
   is ``null`` or omitted in the
   ``options.createCollectionOptions.encryptedFields`` definition.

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

``db.createEncryptedCollection()`` has the following syntax:

```javascript
db.createEncryptedCollection(
   collName,
   {
      provider: kmsProviderName,
      createCollectionOptions: encryptedFieldsMap,
      masterKey: customerMasterKeyCredentials
   }
)
```

## Command Fields

``db.createEncryptedCollection()`` takes these fields:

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

### Wrapper Behavior

The `db.createEncryptedCollection()` method runs in the context
of the current ``db`` and uses the same Queryable Encryption-enabled
connection as the current ``mongosh`` session. Internally, it calls
`ClientEncryption.createEncryptedCollection()` with the current
database name, the specified collection name, and the provided options
document.

When ``options.createCollectionOptions.encryptedFields.fields[*].keyId``
is ``null`` or omitted, the method automatically creates the required
data keys in the key vault and populates the corresponding ``keyId``
values in the created collection's ``encryptedFields`` definition.

## Example

The following example uses a locally managed KMS for the
Queryable Encryption configuration.

.. procedure::
   :style: normal

   .. step:: Create Your Encrypted Connection

      .. include:: /includes/csfle-connection-boilerplate-example-2.rst

   .. step:: Specify which Fields to Encrypt

      Create an ``encryptedFieldsMap`` to specify which fields to encrypt:

      .. code-block:: javascript

         const encryptedFieldsMap = {
           encryptedFields: {
             fields: [
               {
                 path: "secretField",
                 bsonType: "string",
                 queries: { queryType: "equality" },
                 // keyId omitted; db.createEncryptedCollection() generates it
               },
             ],
           },
         };

   .. step:: Create Your Encrypted Collection

      Create an encrypted ``enc.users`` collection using the helper on
      the current database:

      .. code-block:: javascript

         const encDb = encryptedClient.getDB("enc");

         let result = encDb.createEncryptedCollection(
           "users",
           {
             provider: "local",
             createCollectionOptions: encryptedFieldsMap,
             masterKey: {} // masterKey is optional when provider is local
           }
         );

   .. step:: Check Your Result Object

      ``db.createEncryptedCollection()`` returns a result object that
      includes the created collection name and the collection's
      ``encryptedFields`` definition.

      Check the value of ``result.collection`` to confirm the collection
      was created in the desired location, and optionally inspect the
      populated ``encryptedFields``:

      .. code-block:: javascript
         :copyable: false

         enc> result.collection
         enc.users

         enc> result.encryptedFields
         {
           fields: [
             {
               path: "secretField",
               bsonType: "string",
               queries: { queryType: "equality", /* ... */ },
               keyId: UUID("...")
             }
           ]
         }

## Learn More

- For complete documentation on initiating MongoDB connections with
  client-side field level encryption enabled, see `Mongo()`.

- For a complete example of how to create and query an encrypted
  collection, see `qe-quick-start`.
