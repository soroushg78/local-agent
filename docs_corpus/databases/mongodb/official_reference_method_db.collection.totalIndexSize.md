===============================================

# db.collection.totalIndexSize() (mongosh method)

## Definition

.. method:: db.collection.totalIndexSize()

   .. |dbcommand| replace:: :data:`~collStats.totalIndexSize` field returned
      by the `collStats` command

   :returns: The total size of all indexes for the collection.  
   
             If an index uses prefix compression (which is the
             :option:`default for WiredTiger <mongod
             --wiredTigerIndexPrefixCompression>`), the returned size
             reflects the compressed size.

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
