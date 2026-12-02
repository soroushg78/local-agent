====================================

# sh.removeTagRange() (mongosh method)

## Definition

.. method:: sh.removeTagRange(namespace, minimum, maximum)
   
   .. |method| replace:: `sh.removeRangeFromZone()`
   
   .. include:: /includes/fact-zone-sharding-alias.rst

   Removes a specified shard tag from a defined range of shard key values. 
   ``sh.removeTagRange()`` takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The :term:`namespace` of the sharded collection to tag.
          
          
   
      * - ``minimum``
   
        - document
   
        - The minimum value of the :term:`shard key` from the tag. Specify
          the minimum value in the form of ``<fieldname>:<value>``.  This
          value must be of the same BSON type or types as the shard key.
          
          
   
      * - ``maximum``
   
        - document
   
        - The maximum value of the shard key range from the tag.
          Specify the maximum value in the form of ``<fieldname>:<value>``. This
          value must be of the same BSON type or types as the shard key.

   Use ``sh.removeTagRange()`` to ensure that unused or out of
   date ranges are removed and hence chunks are balanced as required.

   Only run ``sh.removeTagRange()`` when connected to a
   `~bin.mongos` instance.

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

Given a shard key of ``{state: 1, zip: 1}``, the following operation
removes an existing tag range covering zip codes in New York State:

```javascript
sh.removeTagRange( "exampledb.collection",
                { state: "NY", zip: MinKey },
                { state: "NY", zip: MaxKey }
              )
```
