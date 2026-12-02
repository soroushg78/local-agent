=============================================================

# ClientEncryption.createEncryptedCollection() (mongosh method)

.. versionadded:: 7.0

.. method:: ClientEncryption.createEncryptedCollection(dbName, collName, clientEncOpts)

   ``ClientEncryption.createEncryptedCollection`` creates an 
   encrypted collection specified by ``collName`` on the database 
   specified by ``dbName``.

> **Note:** 

   In `mongosh`, you can use the helper
   `db.createEncryptedCollection()`, which runs in the context
   of the current database and automatically generates data keys when
   ``keyId`` values are not specified.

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

``ClientEncryption.createEncryptedCollection`` has the 
following syntax:

```javascript
clientEncryption = db.getMongo().getClientEncryption()

clientEncryption.createEncryptedCollection(
  dbName,
  collName,
  {
    provider: kmsProviderName,
    createCollectionOptions: encryptedFieldsMap,
    masterKey: customerMasterKeyCredentials
  }
)
```

## Command Fields

``createEncryptedCollection`` takes these fields:

  :header-rows: 1
  :widths: 20 20 20 80

  * - Field
    - Type
    - Necessity
    - Description

  * - ``dbName``
    - string
    - Required
    - Name of the database to encrypt.

  * - ``collName``
    - string
    - Required
    - Name of the collection to encrypt.

  * - ``clientEncOpts``
    - document
    - Required
    - Options to configure the encrypted collection.

  * - ``clientEncOpts.provider``
    - string
    - Required
    - KMS you are using to store your {+cmk-long+}.

  * - ``clientEncOpts.createCollectionOptions``
    - document
    - Required
    - Fields to encrypt. See `qe-specify-fields-for-encryption`
      for details on how to configure the ``encryptedFieldsMap`` object.

  * - ``clientEncOpts.masterKey``
    - document
    - Optional
    - Specifies the credentials and key identification fields needed to
      access the master key when the KMS Provider is AWS, GCP, or
      Azure. Optional when the KMS Provider is ``local``.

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

## Example

The following example uses a locally managed KMS for the 
Queryable Encryption configuration.

.. procedure::
   :style: normal

   .. step:: Create Your Encrypted Connection

      .. include:: /includes/csfle-connection-boilerplate-example-2.rst

   .. step:: Specify which Fields to Encrypt

      Create an ``encryptedFieldsMaps`` to specify which fields to encrypt:

      .. code-block:: javascript

         const encryptedFieldsMap = {
           encryptedFields: {
             fields: [
               {
                 path: "secretField",
                 bsonType: "string",
                 queries: { queryType: "equality" },
               },
             ],
           },
         };

   .. step:: Create Your Encrypted Collection

      Create an encrypted ``enc.users`` collection:

      .. code-block:: javascript

         clientEncryption = encryptedClient.getClientEncryption();

         let result = clientEncryption.createEncryptedCollection(
           "enc", 
           "users",
           {
             provider: "local",
             createCollectionOptions: encryptedFieldsMap,
             masterKey: {} // masterKey is optional when provider is local
           }
         )

   .. step:: Check Your Result Object

      ``createEncryptedCollection`` returns a large result object with many 
      fields. Check the value of ``result.collection`` to confirm the 
      collection was created in the desired location.

      .. code-block:: javascript
         :copyable: false

         enc> result.collection
         enc.users

## Learn More

- For complete documentation on initiating MongoDB connections with
  client-side field level encryption enabled, see `Mongo()`.

- For a complete example of how to create and query an encrypted 
  collection, see `qe-quick-start`.
