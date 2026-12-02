============================================

# db.collection.storageSize() (mongosh method)

## Definition

.. method:: db.collection.storageSize()

   .. |dbcommand| replace:: :data:`~collStats.storageSize` field returned
      by the `collStats` command

   :returns: The total amount of storage in bytes allocated to this 
             collection for document storage.

             If collection data is compressed (which is the
             :option:`default for WiredTiger <mongod
             --wiredTigerCollectionBlockCompressor>`), the storage size
             reflects the compressed size and may be smaller than the
             value returned by `db.collection.dataSize()`.

   .. include:: /includes/extracts/4.4-changes-repl-state-restrictions-operation.rst

   .. |operations| replace:: `collStats`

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
