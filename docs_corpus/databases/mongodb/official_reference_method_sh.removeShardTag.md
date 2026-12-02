====================================

# sh.removeShardTag() (mongosh method)

## Definition

.. method:: sh.removeShardTag(shard, tag)

   .. |method| replace:: `sh.removeShardFromZone()`

   .. include:: /includes/fact-zone-sharding-alias.rst
   
   Removes the association between a tag and a shard. Only issue
   `sh.removeShardTag()` when connected to a `~bin.mongos`
   instance.

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``shard``
   
        - string
   
        - The name of the shard from which to remove a tag.
          
          
   
      * - ``tag``
   
        - string
   
        - The name of the tag to remove from the shard.

   .. seealso::

      `sh.addShardTag()`
      `sh.addTagRange()`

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
