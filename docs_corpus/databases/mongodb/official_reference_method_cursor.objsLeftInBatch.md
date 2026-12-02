=========================================

# cursor.objsLeftInBatch() (mongosh method)

.. method:: cursor.objsLeftInBatch()

   .. include:: /includes/fact-mongosh-shell-method.rst

   `cursor.objsLeftInBatch()` returns the number of
   documents remaining in the current batch.

   The MongoDB instance returns response in batches. To retrieve
   all the documents from a cursor may require multiple batch
   responses from the MongoDB instance. When there are no more
   documents remaining in the current batch, the cursor will retrieve
   another batch to get more documents until the cursor exhausts.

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
