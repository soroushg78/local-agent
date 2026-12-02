.. _sharding-fundamentals:
.. _sharding-capacity-planning:

# Operational Restrictions in Sharded Clusters

.. TODO add something about which nodes need to be able to communicate
   with other nodes.

.. _sharding-requirements-data:

.. _sharding-operational-restrictions:

## Sharding Operational Restrictions

### Operations Unavailable in Sharded Environments

`$where` does not permit references to the ``db`` object
from the `$where` function. This is uncommon in
un-sharded collections.

### Single Document Modification Operations in Sharded Collections

.. |single-modification-operation-names| replace:: `~db.collection.updateOne()`
   and `~db.collection.deleteOne()`

.. |single-modification-operation-option| replace:: ``multi: false`` or ``justOne`` 

To use |single-modification-operation-names| operations for a sharded
collection that specify the |single-modification-operation-option| option: 

- If you only target one shard, you can use a partial shard key in the query specification or,

- You can provide the :term:`shard key` or the ``_id`` field in the query
  specification.

To use `~db.collection.findOneAndUpdate()` with a sharded
collection, your query filter must include an equality condition on the
:term:`shard key` to compare the key and value in either of these
formats:

```javascript
{ key: value }
{ key: { $eq: value } }
```

.. _sharding-requirements-unique-indexes:

### Unique Indexes in Sharded Collections

MongoDB does not support unique indexes across shards, except when
the unique index contains the full shard key as a prefix of the
index. In these situations MongoDB will enforce uniqueness across
the full key, not a single field.

To learn more, see `manual-maintain-uniqueness-sharded`.

### Consistent Indexes

MongoDB does not guarantee consistent indexes across shards.  Index creation
during `addShard` operations or chunk migrations may not propagate
to new shards.

To check a sharded cluster for consistent indexes, use the
`checkMetadataConsistency` command:

```javascript
db.runCommand( {
   checkMetadataConsistency: 1,
   checkIndexes: true
} )
```

.. _write-concern-maj-ddl-ops:

### Write Concern for DDL Operations

On a sharded cluster, :ref:`DDL (Data Definition Language) operations 
<ddl-operations>` run with write concern :writeconcern:`"majority"`. If
you specify a different write concern, the operation overrides the
provided write concern with ``"majority"``.
