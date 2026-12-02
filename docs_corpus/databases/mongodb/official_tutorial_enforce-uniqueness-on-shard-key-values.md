.. _manual-uniqueness-shard-key-values:

# Enforce Uniqueness on the Shard Key Values

To enforce uniqueness on the shard key values themselves, pass the
``unique`` parameter as ``true`` to the
`sh.shardCollection()` method.

## About this Task

A unique index on the shard key enforces uniqueness on the entire key
combination, not on the individual components of the shard key.

You cannot specify ``unique`` as ``true`` when you use a
`hashed shard key`.

The following restrictions apply when you specify ``unique: true``:

For the full set of constraints that apply to unique indexes on
sharded collections, see
`manual-maintain-uniqueness-sharded`.

## Before You Begin

- Confirm that no existing documents violate the uniqueness constraint
  for the shard key values.

- Connect `~bin.mongosh` to a `~bin.mongos` instance.

## Steps

The following example shards the ``accounts.names`` collection on
``region_id`` and enforces a unique constraint on the shard key
values. 

.. procedure::

   .. step:: Create the index.

      .. code-block:: javascript

         use accounts
         db.names.createIndex( { "region_id": 1 }, { unique: true } )

   .. step:: Shard the collection.

      To shard the collection on the unique ``region_id`` index. The ``unique``
      parameter is the third argument to `sh.shardCollection()`:

      .. code-block:: javascript
 
         sh.shardCollection( "accounts.names", { region_id: 1 }, true )

## Learn More

- `manual-maintain-uniqueness-sharded`

- `sharding-shard-key-unique`

- `index-type-unique`

- `shardCollection`

- `sh.shardCollection`
