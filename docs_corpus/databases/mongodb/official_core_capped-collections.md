.. _manual-capped-collection:
.. _capped_collections_remove_documents:

# Capped Collections

Capped collections are fixed-size collections that insert and retrieve
documents based on insertion order. Capped collections work similarly to
circular buffers: once a collection fills its allocated space, it makes
room for new documents by deleting the oldest documents in the
collection.

## Restrictions

- Capped collections cannot be sharded.

- Capped collections are not supported in `Stable API`
  V1.

- You cannot write to capped collections in :ref:`transactions
  <transactions>`.

- The `$out` aggregation pipeline stage cannot write results
  to a capped collection.

## Command Syntax

The following example creates a capped collection called ``log`` with a
maximum size of 100,000 bytes.

```javascript
db.createCollection( "log", { capped: true, size: 100000 } )
```

For more information on creating capped collections, see
`~db.createCollection()` or `create`.

## Use Cases

Generally, `TTL (Time To Live) indexes` offer
better performance and more flexibility than capped collections. TTL
indexes expire and remove data from normal collections based on the
value of a date-typed field and a TTL value for the index.

Capped collections serialize write operations and therefore have worse 
concurrent insert, update, and delete performance than non-capped 
collections. Before you create a capped collection, consider if you 
can use a TTL index instead.

The most common use case for a capped collection is to store log
information. When the capped collection reaches its maximum size, old
log entries are automatically overwritten with new entries.

## Get Started

To create and query capped collections, see these pages:

- `capped-collections-create`

- `capped-collections-query`

- `capped-collections-check`

- `capped-collections-convert`

- `capped-collections-change-size`

- `capped-collections-change-max-docs`

.. _capped-collections-recommendations-and-restrictions:

## Behavior

.. _capped-collections-oplog:

### Oplog Collection

The :term:`oplog.rs <oplog>` collection that stores a log
of the operations in a :term:`replica set` uses a capped collection.

Unlike other capped collections, the oplog can grow past its configured
size limit to avoid deleting the :data:`majority commit point
<replSetGetStatus.optimes.lastCommittedOpTime>`.

> **Note:** 

   MongoDB rounds the capped size of the oplog up to the nearest
   integer multiple of 256, in bytes.

### _id Index

Capped collections have an ``_id`` field and an index on the ``_id``
field by default.

### Updates

Avoid updating data in a capped collection. Updates can
expand your data beyond the collection's allocated space and
cause unexpected behavior.

### Query Efficiency

Use :term:`natural ordering <natural order>` to retrieve the most
recently inserted elements from the collection efficiently. This is
similar to using the ``tail`` command on a log file.

### Tailable Cursor

You can use a :term:`tailable cursor` with capped collections.
Similar to the Unix ``tail -f`` command, a tailable cursor
continuously retrieves new documents from the end of a capped
collection as they are inserted.

For information on creating a tailable cursor, see
`tailable-cursors-landing-page`.

### Multiple Concurrent Writes

If there are concurrent writers to a capped collection, MongoDB does not
guarantee that documents are returned in insertion order.

### Read Concern Snapshot

Starting in MongoDB 8.0, you can use read concern
:readconcern:`"snapshot"` on `capped`
collections.

## Learn More

- `index-feature-ttl`

- `index-properties`

- `indexing-strategies`

.. toctree::
   :titlesonly:

   Create </core/capped-collections/create-capped-collection>
   Query </core/capped-collections/query-capped-collection>
   Verify </core/capped-collections/check-if-collection-is-capped>
   Convert </core/capped-collections/convert-collection-to-capped>
   Change Size </core/capped-collections/change-size-capped-collection>
   Change Limits </core/capped-collections/change-max-docs-capped-collection>
