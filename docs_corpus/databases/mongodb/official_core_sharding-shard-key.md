.. _sharding-shard-key:
.. _shard-key:
.. _sharding-internals-shard-keys:

# Shard Keys

.. dismissible-skills-card::
   :skill: Sharding Strategies
   :url: https://learn.mongodb.com/skills?openTab=sharding

The shard key is either a single indexed :term:`field` or multiple
fields covered by a :term:`compound index` that determines the
distribution of the collection's :term:`documents <document>` among the
cluster's :term:`shards <shard>`. For details, see 
:ref:`<sharding-shard-key-indexes>`.

MongoDB divides the span of shard key values (or hashed shard key
values) into non-overlapping ranges. Each range is associated with a
:term:`chunk`, and MongoDB attempts to distribute chunks evenly among
the shards in the cluster.

.. _shard-a-collection:
.. _sharding-shard-key-creation:

## Shard a Collection

You can use the `~bin.mongosh` method `sh.shardCollection()` to
shard a collection. To shard a collection, you must specify the full namespace 
of the collection that you want to shard and the shard key.

```javascript
sh.shardCollection(<namespace>, <key>) // Optional parameters omitted
```

For more information on the sharding method, see
`sh.shardCollection()`.

.. _choose-a-shard-key:

## Choose a Shard Key

The choice of shard key affects the creation and :ref:`distribution of
data <sharding-balancing>` across the available :term:`shards
<shard>`. The ideal shard key allows MongoDB to distribute documents
evenly throughout the cluster while also facilitating common query
patterns.

For details, see the :ref:`Choose a Shard Key 
<sharding-internals-choose-shard-key>` page.

## Change a Shard Key

You can change a shard key in two ways:

- You can `refine a shard key` by adding fields to your existing key.
- You can change a shard key entirely and `reshard a collection`
  with the new key.

For details, see the :ref:`Change a Shard Key 
<change-a-shard-key>` page.

## Change Shard Key Field Value for a Document

You can change the value for the shard key field in any
document in your collection unless the shard key field is
the ``_id`` field. This can affect which shard the document
lives on.

For details, see :ref:`<update-shard-key>`.

.. _shard-key-missing:

## Set Missing Shard Key Fields

Documents in your collection can be missing fields that your shard
key specifies. By default, documents that are missing fields specified
by your shard key live in the same chunk range as shard keys with
null values.

For details, see :ref:`<shard-key-missing-set>`.

## Display a Shard Key

Use `db.printShardingStatus()` to display the shard key used
for your collection.

For details, see :ref:`<sharding-display-shard-key>`.

## Troubleshoot

Common issues caused by a suboptimal shard key are:

- Jumbo chunks 
- Uneven load distribution
- Decreased query performance

For details, see :ref:`Troubleshoot Shard Keys 
<shardkey-troubleshoot-shard-keys>`.

.. toctree::
   :titlesonly:

   Shard Key Indexes </core/sharding-shard-key-indexes.txt>
   Maintain Uniqueness </tutorial/maintain-uniqueness-in-sharded-clusters.txt>
   Choose Shard Key </core/sharding-choose-a-shard-key.txt>
   Change Shard Key </core/sharding-change-a-shard-key.txt>
   Change Shard Key Value </core/sharding-change-shard-key-value.txt>
   Set Missing Key Fields </core/sharding-set-missing-shard-key-fields.txt>
   Display a Shard Key </core/sharding-find-shard-key.txt>
   Troubleshoot </core/sharding-troubleshooting-shard-keys.txt>
