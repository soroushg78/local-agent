==========================================

# db.collection.totalSize() (mongosh method)

## Definition

.. method:: db.collection.totalSize()

   .. |dbcommand| replace:: :data:`~collStats.totalSize` field returned by the
      `collStats` command

   :returns: The total size in bytes of the data in the collection plus
             the size of every index on the collection.
             
             If collection data is compressed (which is the
             :option:`default for WiredTiger <mongod
             --wiredTigerCollectionBlockCompressor>`), the returned
             size reflects the compressed size of the collection data.

             If an index uses prefix compression (which is the
             :option:`default for WiredTiger <mongod
             --wiredTigerIndexPrefixCompression>`), the returned size
             reflects the compressed size of the index.

   The value returned is the sum of
   `db.collection.storageSize()` and
   `db.collection.totalIndexSize()` in bytes.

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
