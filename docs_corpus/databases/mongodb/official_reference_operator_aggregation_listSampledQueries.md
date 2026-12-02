=======================================

# $listSampledQueries (aggregation stage)

## Definition

.. pipeline:: $listSampledQueries

   Returns sampled queries for all collections or a specific 
   collection. Sampled queries are used by the
   ``analyzeShardKey`` command to calculate metrics about the read and 
   write distribution of a shard key.

## Syntax

``$listSampledQueries`` has this syntax:

```javascript
{  
   $listSampledQueries: { namespace: <namespace> } 
}
```

## Behavior

- To list sampled queries for a single collection, specify
  the collection in the ``namespace`` argument.

- To list sampled queries for all collections, omit the ``namespace``
  argument.

## Access Control

``$listSampledQueries`` requires the :authrole:`clusterMonitor` role 
on the cluster. 

## Limitations

- You cannot use ``$listSampledQueries`` on Atlas
  :atlas:`multi-tenant </build-multi-tenant-arch>`
  configurations.
- You cannot use ``$listSampledQueries`` on standalone deployments.
- You cannot use ``$listSampledQueries`` directly against a
  :option:`--shardsvr <mongod --shardsvr>` replica set.
  When running on a sharded cluster, ``$listSampledQueries``
  must run against a ``mongos``.

## Examples

.. tabs-drivers::

   .. tab:: 
      :tabid: shell

      List Sampled Queries for All Collections

      The following aggregation operation lists all sampled queries for all
      collections in the replica set:

      .. code-block:: javascript

        db.aggregate( [  { $listSampledQueries: {  } } ] )

      List Sampled Queries for A Specific Collection

      The following aggregation operation lists all sampled queries for a 
      ``post`` collection in the ``social`` database:

      .. code-block:: javascript

        db.aggregate( [  { $listSampledQueries: { namespace: "social.post" } } ] )
    
   .. tab:: 
      :tabid: nodejs
      
      To use the {+node-driver-full+} to add a ``$listSampledQueries`` stage to
      an aggregation pipeline, use the ``$listSampledQueries`` operator in a
      pipeline object.

      List Sampled Queries for All Collections

      The following aggregation operation lists all sampled queries for all
      collections in the replica set:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listSampledQueries
         :end-before: //end listSampledQueries
         :language: javascript
         :dedent: 2

      List Sampled Queries for A Specific Collection

      The following aggregation operation lists all sampled queries for the
      ``movies`` collection in the ``sample_mflix`` database:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
        :start-after: //start listSampledQueriesWithNamespace
        :end-before: //end listSampledQueriesWithNamespace
        :language: javascript
        :dedent: 2

## Output

The output fields differ for read and write queries.

### Read Queries

```none
{
   _id: <uuid>,  
   ns: "<database>.<collection>",
   collectionUuid: <collUUID>,
   cmdName: <find|aggregate|count|distinct>,
   cmd: {
     filter: <object>,
     collation: <object>,
     let: <object>
   },
   expireAt: <date>
}
```

### Write Queries

```none
{
   _id: <uuid>,
   ns: "<database>.<collection>",
   collectionUuid: <collUUID>,
   cmdName: <update|delete|findAndModify>,
   cmd: <object>,
   expireAt: <date>
}
```
