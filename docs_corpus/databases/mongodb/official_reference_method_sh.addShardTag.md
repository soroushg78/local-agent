.. _sharding-add-shard-tag:

# sh.addShardTag() (mongosh method)

## Definition

.. method:: sh.addShardTag(shard, tag)

   .. |method| replace:: `sh.addShardToZone()`
   
   .. include:: /includes/fact-zone-sharding-alias.rst
   
   Associates a shard with a tag or identifier. MongoDB uses these
   identifiers to direct :term:`chunks <chunk>` that fall within a
   tagged range to specific shards. `sh.addTagRange()`
   associates chunk ranges with tag ranges.

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``shard``
   
        - string
   
        - The name of the shard to which to give a specific tag.
          
          
   
      * - ``tag``
   
        - string
   
        - The name of the tag to add to the shard.
          
          
   

   Only issue `sh.addShardTag()` when connected to a
   `~bin.mongos` instance.

   .. tip::
   
      .. include:: /includes/extracts/zoned-sharding-pre-define-zone.rst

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

## Example

The following example adds three tags, ``NYC``, ``LAX``, and ``NRT``, to
three shards:

```javascript
sh.addShardTag("shard0000", "NYC")
sh.addShardTag("shard0001", "LAX")
sh.addShardTag("shard0002", "NRT")
```

.. seealso::

   - `sh.addTagRange()`
   - `sh.removeShardTag()`
