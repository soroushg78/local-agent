======================================

# sh.disableBalancing() (mongosh method)

## Description

.. method:: sh.disableBalancing(namespace)

   Disables the balancer for the
   specified sharded collection. This does not affect the balancing of
   :term:`chunks <chunk>` for other sharded collections in the same cluster.

   .. important::

      You can only run `sh.disableBalancing()` on a
      `~bin.mongos` instance. `sh.disableBalancing()`
      errors if run on `~bin.mongod` instance.

   The `sh.disableBalancing()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The :term:`namespace` of the collection.
          
          
   

   For more information on the balancing process, see
   `/tutorial/manage-sharded-cluster-balancer` and
   `sharding-balancing`.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
