.. _qe-fundamentals-enable-qe:

# Enabling {+qe+} when Creating Collections

## Overview

Enable {+qe+} at collection creation. You can't encrypt fields on
documents that are already in a collection.

> **Note:** 

   Explicitly create your collection, rather than creating it implicitly
   with an insert operation. When you create a collection using
   ``createCollection()``, MongoDB creates an index on the encrypted
   fields. Without this index, queries on encrypted fields may run
   slowly.

Enable {+qe+} on a Collection

You can enable {+qe+} on fields in one of two ways. The following
examples use Node.js to enable {+qe+}:

-  Pass the {+enc-schema+}, represented by the ``encryptedFieldsObject`` 
   constant, to the client that the application uses to create the collection:

   .. code-block:: javascript
      :emphasize-lines: 8-10

      const client = new MongoClient(uri, {
         autoEncryption: {
            keyVaultNameSpace: "<your keyvault namespace>",
            kmsProviders: "<your kms provider>",
            extraOptions: {
               cryptSharedLibPath: "<path to {+shared-library+}>"
            },
            encryptedFieldsMap: {
               "<databaseName.collectionName>": { encryptedFieldsObject }
            }
         }

         ...

         await client.db("<database name>").createEncryptedCollection("<collection name>");
      }

   For more information on ``autoEncryption`` configuration options, see the
   section on `qe-reference-mongo-client`.

-  Pass the {+enc-schema+} ``encryptedFieldsObject`` to 
   ``createEncryptedCollection()``:

   .. code-block:: javascript

      await encryptedDB.createEncryptedCollection("<collection name>", {
         encryptedFields: encryptedFieldsObject
      });

   .. tip::

      Specify the ``encryptedFieldsObject`` when you create the
      collection, and also when you create a client to access the 
      collection. For more information about the security considerations of not
      defining the ``encryptedFieldsObject``, see :ref:`Security Considerations
      <qe-csfle-security-considerations>`.
