=========================================

# db.printShardingStatus() (mongosh method)

## Definition

.. method:: db.printShardingStatus()

   Prints a formatted report of the sharding configuration and the
   information regarding existing chunks in a :term:`sharded cluster`.

   Only use `db.printShardingStatus()` when connected to a
   `~bin.mongos` instance.

   The `db.printShardingStatus()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``verbose``
   
        - boolean
   
        - Optional. Determines the level of verbosity.
        
          If ``true``, the method displays:
        
          - Full details of the chunk distribution across shards even if
            you have 20 or more chunks, as well as the number of chunks
            on each shard.

          - Details of :ref:`active mongos instances
            <sharding-status-mongoses>`.
                                
          If ``false``, the method displays:

          - Full details of the chunk distribution across shards only if
            you have less than 20 chunks. If you have 20 or more chunks,
            the method instead returns a ``too many chunks to print ...``
            message, showing only the number of chunks on each shard.
          
          - Only the :ref:`version and number of active mongos
            instances <sharding-status-mongoses>`.

          The default verbose value is ``false``.

   See `/reference/method/sh.status` for details of the output.

   .. |method| replace:: `db.printShardingStatus()`
   .. |method-alternative| replace:: `/reference/config-database/`

   .. include:: /includes/note-method-does-not-return-json.rst

   .. seealso::

      `sh.status()`

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
