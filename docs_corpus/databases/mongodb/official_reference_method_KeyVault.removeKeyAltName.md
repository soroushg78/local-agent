.. _keyvault-removekeyaltname-method:

# KeyVault.removeKeyAltName() (mongosh method)

.. method:: KeyVault.removeKeyAltName(UUID, keyAltName)

   Removes the specified ``keyAltName`` from the data encryption key
   with the specified ``UUID``. The data encryption key must exist in
   the key vault associated with the database connection.

   This method is an alias for
   `~KeyVault.removeKeyAlternateName()`.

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

.. seealso::

   `~KeyVault.removeKeyAlternateName()`.
