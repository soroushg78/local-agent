======================================

# sh.enableBalancing() (mongosh method)

## Description

.. method:: sh.enableBalancing(namespace)

   Enables the balancer for the specified namespace of the sharded collection.

   .. important::

      You can only run `sh.enableBalancing()` on a
      `~bin.mongos` instance. `sh.enableBalancing()`
      errors if run on `~bin.mongod` instance.

   The `sh.enableBalancing()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The :term:`namespace` of the collection.

   .. important:: 

      `sh.enableBalancing()` does not *start*
      balancing. Rather, it allows balancing of this collection the
      next time the balancer runs.

   For more information on the balancing process, see
   `/tutorial/manage-sharded-cluster-balancer` and
   `sharding-balancing`.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
