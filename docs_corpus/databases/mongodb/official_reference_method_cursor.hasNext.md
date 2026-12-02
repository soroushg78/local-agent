=================================

# cursor.hasNext() (mongosh method)

.. method:: cursor.hasNext()

   .. include:: /includes/fact-mongosh-shell-method.rst

   :returns: Boolean.

   `cursor.hasNext()` returns ``true`` if the cursor returned by
   the `db.collection.find()` query can iterate further to
   return more documents. If the client-side cursor batch is empty and the
   server has more data, ``hasNext()`` fetches the next batch from the server.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
