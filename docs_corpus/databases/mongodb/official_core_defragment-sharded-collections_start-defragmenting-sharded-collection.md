.. _start-defragmenting-sharded-collection:

# Start Defragmenting a Sharded Collection

To start defragmenting a sharded collection, use the
`configureCollectionBalancing` command with the
``defragmentCollection`` option set to ``true``.

## About this Task

Fragmentation is where a sharded collection's data is broken up into an
unnecessarily large number of small chunks. This can increase operation
times of CRUD operations run on that collection. Defragmentation reduces
the number of chunks by merging smaller chunks into larger ones,
resulting in lower CRUD operation times.

If CRUD operation times are acceptable, you don't need to defragment
collections.

The following table summarizes defragmentation information for various
MongoDB versions.

The procedure in this task uses an example sharded collection named
``ordersShardedCollection`` in a database named ``test``.

You can use your own sharded collection and database in the procedure.

## Before you Begin

Connect to `~bin.mongos`.

## Procedure

.. procedure::
   :style: normal

   .. step:: Start defragmenting the collection

      Run:

      .. code-block:: javascript

         db.adminCommand(
            {
               configureCollectionBalancing: "test.ordersShardedCollection",
               defragmentCollection: true
            }
         )

   .. step:: Ensure defragmentation started

      Ensure ``ok`` is ``1`` in the command output, which indicates the
      command execution was successful:

      .. code-block:: javascript
         :copyable: false
         :emphasize-lines: 2

         {
            ok: 1,
            '$clusterTime': {
               clusterTime: Timestamp({ t: 1677616966, i: 8 }),
               signature: {
                  hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
                  keyId: Long("0")
               }
            },
            operationTime: Timestamp({ t: 1677616966, i: 8 })
         }

## Next Steps

You can monitor the collection's defragmentation progress. For details,
see `monitor-defragmentation-sharded-collection`.

## Learn More

- Print shard status, see `db.printShardingStatus()`
- Retrieve shard status details, see `sh.status()` 
- View shard status collection fields, see
  `sharding-status-collection-fields`
- See active mongos instances, see `sharding-status-mongoses`
- Monitor shards using MongoDB Atlas, see `Review Sharded Clusters
  <https://www.mongodb.com/docs/atlas/review-sharded-cluster-metrics/#review-sharded-clusters/>`__
