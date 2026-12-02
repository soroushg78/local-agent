==================================================

# sh.shardAndDistributeCollection() (mongosh method)

.. |command| replace:: ``sh.shardAndDistributeCollection``

## Definition

.. method:: sh.shardAndDistributeCollection(namespace, key, unique, options)

   Shards a collection and immediately redistributes the data using the provided 
   :term:`shard key`. The immediate redistribution of data allows for faster 
   data movement and reduced impact to workloads.

   .. include:: /includes/fact-mongosh-shell-method.rst

   Running ``sh.shardAndDistributeCollection()`` in `~bin.mongosh` has  
   the same result as consecutively running the `shardCollection` and 
   `reshardCollection` commands.

## Parameters

``sh.shardAndDistributeCollection()`` takes the following parameters:

The ``options`` argument supports the following options:

## Considerations

The following factors can impact performance or the distribution of your data.

### Shard Keys

Although you can `change your shard key`
later, carefully consider your shard key choice to optimize scalability and 
perfomance.

### Shard Keys on Time Series Collections

When sharding time series collections, you can only specify
the following fields in the shard key:

- The ``metaField``
- Sub-fields of ``metaField``
- The ``timeField``

You may specify combinations of these fields in the shard key. No other
fields, including ``_id``, are allowed in the shard key pattern.

When you specify the shard key:

- ``metaField`` can be either a:

  - `Hashed shard key`
  - `Ranged shard key`

- ``timeField`` must be:

  - A `ranged shard key`
  - At the end of the shard key pattern

> **Note:** 

   Avoid specifying **only** the ``timeField`` as the shard key. Since
   the ``timeField`` :ref:`increases monotonically
   <shard-key-monotonic>`, it may result in all writes appearing on a
   single chunk within the cluster. Ideally, data is evenly distributed
   across chunks.

   To learn how to best choose a shard key, see:

   - `sharding-shard-key-requirements`
   - `MongoDB Blog: On Selecting a Shard Key for MongoDB
     <https://www.mongodb.com/blog/post/on-selecting-a-shard-key-for-mongodb>`__.

.. seealso::

  - `sharding-shard-key`
  - `sharding-shard-key-selection`

### Hashed Shard Keys

`Hashed shard keys` use a
`hashed index` or a
`compound hashed index`
as the shard key.

To specify a hashed shard key field, use ``field: "hashed"`` .

> **Note:** 
   
   If chunk migrations are in progress while creating a hashed
   shard key collection, the initial chunk distribution may be
   uneven until the balancer automatically balances the
   collection.

.. seealso::

   `sharding-hashed`

### Zone Sharding and Initial Chunk Distribution

For an example, see `pre-define-zone-range-example`. If sharding a
collection using a ranged or single-field hashed shard key, the
``numInitialChunks`` option has no effect if zones and zone ranges have
been defined for the empty collection.

To shard a collection using a :ref:`compound hashed index
<index-type-compound-hashed>`, see
`sh.shardCollection-zones-compound-hashed`.

### Initial Chunk Distribution with Compound Hashed Indexes

The ``numInitialChunks`` option has no effect if zones and zone ranges
have been defined for the empty collection *and*
`presplitHashedZones`
is ``false``.

For an example, see `pre-define-zone-range-hashed-example`.

.. seealso::

   `initial-ranges`
 

### Uniqueness

If you specify ``unique: true``, you must create the index
before using ``sh.shardAndDistributeCollection()``.
  
Although you can have a unique :term:`compound index` where the shard
key is a `prefix`, if you use the ``unique``
parameter, the collection must have a unique index that is on the shard
key.

.. seealso:: 
  
   `Sharded Collection and Unique Indexes`

### Collation

If the collection has a default `collation`,
the |command| command must include a ``collation`` parameter with the
value ``{ locale: "simple" }``. For non-empty collections with a
default collation, you must have at least one index with the simple
collation whose fields support the shard key pattern.

You do not need to specify the ``collation`` option for collections
without a collation. If you do specify the collation option for
a collection with no collation, it will have no effect.

### Write Concern

## Examples

The following examples show how you can use the 
``sh.shardAndDistributeCollection()`` method with or without optional 
parameters. 

### Simple Usage

A database named ``records`` contains a collection named ``people``. The 
following command shards the collection by the ``zipcode`` field and 
immediately redistributes the data in the ``records.people`` collection:

```javascript
sh.shardAndDistributeCollection("records.people", { zipcode: 1 } )
```

### Usage with Options

The ``phonebook`` database has a ``contacts`` collection with no
default `collation`. The 
following example uses ``sh.shardAndDistributeCollection()`` to shard and 
redistribute the ``phonebook.contacts`` collection with:

- A `Hashed shard key` on the
  ``last_name`` field.
- ``5`` initial chunks.
- ``simple`` collation.

```javascript
sh.shardAndDistributeCollection(
  "phonebook.contacts",
  { last_name: "hashed" },
  false,
  {
    numInitialChunks: 5,
    collation: { locale: "simple" }
  }
)
```

## Learn More

- `reshardCollection`
- `sh.balancerCollectionStatus()`
- `shardCollection`
- `sharding-background`
