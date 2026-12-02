=========================================

# db.collection.dataSize() (mongosh method)

## Definition

.. method:: db.collection.dataSize()

   .. |dbcommand| replace:: :data:`~collStats.size` field returned by the
      `collStats` command

   :returns: The size in bytes of the collection.
   
             :option:`Data compression <mongod
             --wiredTigerCollectionBlockCompressor>` does not affect
             this value.

   .. include:: /includes/extracts/4.4-changes-repl-state-restrictions-operation.rst

   .. |operations| replace:: `collStats`

## Compatibility

.. |command| replace:: method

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
