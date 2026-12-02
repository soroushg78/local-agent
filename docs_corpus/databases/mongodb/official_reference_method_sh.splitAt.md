=============================

# sh.splitAt() (mongosh method)

## Definition

.. method:: sh.splitAt(namespace, query)

   Splits a chunk at the shard key value specified by the query.

   .. |dbcommand| replace:: `split` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The namespace (i.e. ``<database>.<collection>``) of the sharded
          collection that contains the chunk to split.
          
          
   
      * - ``query``
   
        - document
   
        - A query document that specifies the :term:`shard key` value at which
          to split the chunk.
          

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

## Consideration

In most circumstances, you should leave chunk splitting to the
automated processes within MongoDB. However, when initially deploying a
:term:`sharded cluster`, it may be beneficial to :term:`pre-split
<pre-splitting>` manually an empty collection using methods such as
`sh.splitAt()`.

## Behavior

`sh.splitAt()` splits the original chunk into two chunks. One
chunk has a shard key range that starts with the original lower bound
(inclusive) and ends at the specified shard key value (exclusive). The
other chunk has a shard key range that starts with the specified shard
key value (inclusive) as the lower bound and ends at the original upper
bound (exclusive).

To split a chunk at its median point instead, see
`sh.splitFind()`.

## Example

For the sharded collection ``test.foo``, the following example splits a
chunk at the shard key value ``x: 70``.

```javascript
sh.splitAt( "test.foo", { x: 70 } )
```
