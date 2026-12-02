==========================================

# db.printCollectionStats() (mongosh method)

.. method:: db.printCollectionStats()

   Provides a wrapper around the `db.collection.stats()`
   method. Returns statistics from every collection separated by three
   hyphen characters.

   .. |method| replace:: `db.printCollectionStats()`
   .. |method-alternative| replace:: `db.collection.stats()`

   .. include:: /includes/note-method-does-not-return-json.rst

   .. seealso::

      `/reference/command/collStats`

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
