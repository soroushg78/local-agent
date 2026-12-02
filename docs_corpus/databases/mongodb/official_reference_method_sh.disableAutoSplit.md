====================================

# sh.disableAutoSplit (mongosh method)

> **Note:** 

   .. include:: /includes/autosplit-no-operation.rst

## Description

.. method:: sh.disableAutoSplit()

   Disables the autosplit flag in the :data:`config.settings`
   collection. When auto-splitting is enabled for a sharded cluster,
   MongoDB automatically splits chunks based on the shard key values
   the chunk represents to keep the chunks from growing too large.
   
   You can only run `sh.disableAutoSplit()` from a
   `~bin.mongosh` session that is connected to a
   `~bin.mongos` instance. `sh.disableAutoSplit()`
   errors if run on a `~bin.mongod` instance.

   .. note::

      .. include:: /includes/extracts/4.2-changes-stop-balancer-autosplit.rst

   .. seealso::

      - `/tutorial/manage-sharded-cluster-balancer`
      - `sharding-balancing`
