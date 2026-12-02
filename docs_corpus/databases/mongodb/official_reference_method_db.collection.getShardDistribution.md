=====================================================

# db.collection.getShardDistribution() (mongosh method)

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for a language-specific driver, such as Node.js.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

## Definition

.. method:: db.collection.getShardDistribution()

   Prints the data distribution statistics for a :term:`sharded
   <sharding>` collection.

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

## Syntax

The `~db.collection.getShardDistribution()` method has the following 
form: 

```javascript
db.collection.getShardDistribution()
```

## Output

> **Note:** 

  The behavior of ``getShardDistribution()`` changed in MongoDB Shell
  version 2.3.3:
  
  - Starting in MongoDB Shell version 2.3.3, ``getShardDistribution()``
    only contains regular sharded data and does not account for
    :term:`orphaned documents <orphaned document>`.
    
  - Prior to MongoDB Shell version 2.3.3, ``getShardDistribution()``
    accounts for both regular sharded data and orphaned documents
    pending deletion. If the collection contains orphaned documents,
    ``getShardDistribution()`` might indicate that the collection is
    unbalanced even if the collection is balanced in terms of regular
    data. The shard containing orphaned data has more documents and
    greater data size, but the same number of chunks compared to other
    shards.

### Sample Output

The following is a sample output for the distribution of a sharded
collection:

```none
Shard shard01 at shard01/localhost:27018
{
  data: '38.14MB',
  docs: 1000003,
  chunks: 2,
  'estimated data per chunk': '19.07B',
  'estimated docs per chunk': 500001
}
---
Shard shard02 at shard02/localhost:27019
{
  data: '38.14B',
  docs: 999999,
  chunks: 3,
  'estimated data per chunk': '12.71B',
  'estimated docs per chunk': 333333
}
---
Totals
{
  data: '76.29B',
  docs: 2000002,
  chunks: 5,
  'Shard shard01': [ '50 % data', '50 % docs in cluster', '40B avg obj size on shard' ],
  'Shard shard02': [ '49.99 % data', '49.99 % docs in cluster', '40B avg obj size on shard' ]
}
```

### Output Fields

```none
Shard shard01 at <host-a>   {
  data: <size-a>,
  docs: <count-a>,
  chunks: <number of chunks-a>,
  'estimated data per chunk': <size-a>/<number of chunks-a>,
  'estimated docs per chunk': <count-a>/<number of chunks-a>
}
---
Shard shard02 at <host-b>
{
  data: <size-b>,
  docs: <count-b>,
  chunks: <number of chunks-b>,
  'estimated data per chunk': <size-b>/<number of chunks-b>,
  'estimated docs per chunk': <count-b>/<number of chunks-b>
}
---
Totals
{
  data: <stats.size>,
  docs: <stats.count>,
  chunks: <calc total chunks>,
  Shard shard01: [ <estDataPercent-a> % data, <estDocPercent-a> % docs in cluster, stats.shards[ <shard-a> ].avgObjSize avg obj size on shard ],
  Shard shard02: [ <estDataPercent-b> % data, <estDocPercent-b> % docs in cluster, stats.shards[ <shard-b> ].avgObjSize avg obj size on shard ]
}
```

The output information displays:

## Behavior

.. |cmd| replace:: ``db.collection.getShardDistribution()``
.. |opt| replace:: count and size

After an unclean shutdown of a `~bin.mongod` using the :doc:`Wired Tiger
</core/wiredtiger>` storage engine, |opt| statistics reported by
|cmd| may be inaccurate.

The amount of drift depends on the number of insert, update, or delete
operations performed between the last :ref:`checkpoint
<storage-wiredtiger-checkpoints>` and the unclean shutdown. Checkpoints
usually occur every 60 seconds. However, `~bin.mongod` instances running
with non-default :option:`--syncdelay <mongod --syncdelay>` settings may have more or less frequent
checkpoints.

Run `validate` on each collection on the `~bin.mongod`
to restore statistics after an unclean shutdown.

After an unclean shutdown:

- `validate` updates the :ref:`count statistic
  <collstat-count>` in the `collStats` :ref:`output
  <collStats-output>` with the latest value.

- Other statistics like the number of documents inserted or removed in
  the `collStats` `output` are
  estimates.
