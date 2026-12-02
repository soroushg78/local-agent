.. _resharding-for-adding-and-removing-shards-tutorial:

# Resharding for Adding and Removing Shards

## About this Task

You can use resharding to distribute your sharded collections to new 
shards. You can also use it to remove shards faster than chunk 
migrations.

The resharding operation performs these phases in order:

#. The clone phase duplicates the current collection data.
#. The building indexes phase builds indexes on the resharded collection.
#. The catch-up phase applies any pending write operations to the 
   resharded collection.
#. The commit phase renames the temporary collection and drops the old 
   collection to perform a cut-over.

## Before you Begin

Before you reshard, you must calculate your cluster's 
:ref:`<resharding-storage-req>`, :ref:`<resharding-latency-req>`,
and any :ref:`<resharding-addl-reqs>`.

.. _resharding-storage-req:

### Storage Requirements

Calculate the required storage space for the resharding operation by 
adding your collection size and index size, assuming a minimum oplog 
window of 24 hours by using this formula:

```none
Available storage required on each shard = [(collection size + index size) *2 ] / number of shards the collection will be distributed across.
```

For example, a 2TB collection and 400GB of indexes distributed across 
4 shards will need a minimum of 1.2TB of available storage per shard:

```none
[ (2 TB + 400GB) * 2 ] / 4 shards = 1.2 TB / shard
```

You must confirm that you have the available storage space in your 
cluster.

If there is insufficient space or I/O headroom available, you must 
increase the storage size. If there is insufficient CPU headroom, you 
must scale up the cluster by selecting a higher instance size.

> **Note:** 

   If your MongoDB cluster is hosted on Atlas, you can use the Atlas UI to 
   review storage, CPU, and I/O headroom metrics.

.. _resharding-latency-req:

### Latency Requirements

You must ensure that your application can tolerate two seconds where 
the collection being resharded blocks writes. When writes are blocked, 
your application experiences an increase in latency. If your workload 
cannot tolerate this requirement, use chunk migrations to balance your 
cluster.

### Reshard Limitations

.. Limitations on resharding/rewriting collections

- .. include:: /includes/fact-resharding-concurrency.rst

- If the collection uses `Atlas Search`, the
  search index becomes unavailable after the operation
  completes. To restore it, manually rebuild the search index.

- Collections that use queryable encryption are not supported.

.. _resharding-addl-reqs:

### Additional Resource Requirements

Your cluster must meet these additional requirements:

- A minimum oplog window of 24 hours.
- I/O capacity below 50%.
- CPU load below 80%.

## Steps

.. procedure::
   :style: normal
   
   .. step:: Add or remove shards to your cluster.

      To add shards to your cluster, see 
      :ref:`<sharding-procedure-add-shard>`. To remove shards from your
      cluster, see :ref:`<remove-shards-from-cluster-tutorial>`.

   .. step:: Reshard sharded collections one at a time to the same shard key.

      Use the ``reshardCollection`` command with the ``forceRedistribution`` 
      option to redistribute data across the cluster.
      
      .. code-block:: javascript

         db.adminCommand( 
            {
               reshardCollection: "<db>.<collection>",
               key: { "<shardkey>" },
               forceRedistribution: true
            } 
         )

      Resharding with ``forceRedistribution: true`` rewrites the data 
      across all shards in the cluster that are not in a draining state.
      By default, resharding uses ``numInitialChunks: 90``. Resharding 
      creates at least ``numInitialChunks - 1`` chunks in a cluster. If 
      you have more than 90 shards, specify a higher number of 
      ``numInitialChunks`` in the ``reshardCollection`` command.

      .. note::
   
         .. include:: /includes/fact-resharding-if-key-is-hashed.rst
            
   .. step:: Monitor the resharding operation. 
   
      To monitor the resharding operation, you can use the
      `$currentOp` pipeline stage:
   
      .. code-block:: javascript
   
         db.getSiblingDB("admin").aggregate(
            [
              { $currentOp: { allUsers: true, localOps: false } },
              {
                $match: {
                  type: "op",
                  "originatingCommand.reshardCollection": "<database>.<collection>"
                }
              }
            ]
         )
   
      .. note::
   
         To see updated values, you need to continuously run the
         pipeline.
   
      The `$currentOp` pipeline outputs:
   
      - ``totalOperationTimeElapsedSecs``: elapsed operation time in
        seconds
      - .. include:: /includes/remainingOperationTimeEstimatedSecs-details.rst
   
      .. code-block:: javascript
   
         [
           {
             shard: '<shard>',
             type: 'op',
             desc: 'ReshardingRecipientService | ReshardingDonorService | ReshardingCoordinatorService <reshardingUUID>',
             op: 'command',
             ns: '<database>.<collection>',
             originatingCommand: {
               reshardCollection: '<database>.<collection>',
               key: <shardkey>,
               unique: <boolean>,
               collation: { locale: 'simple' }
             },
             totalOperationTimeElapsedSecs: <number>,
             remainingOperationTimeEstimatedSecs: <number>,
             ...
           },
           ...
         ]
      
      Resharding with ``forceRedistribution: true`` rewrites the 
      collection data to all the relevant shards and drops the old 
      collection. It is the fastest method to move data in a cluster.

## Learn More

- :ref:`<reshard-to-same-key>`
- :ref:`<sharding-resharding>`
- `sh.reshardCollection()`
