.. _clustered-collections:

# Clustered Collections

.. versionadded:: 5.3

.. |Clustered-collections| replace:: Clustered collections

|Clustered-collections| store documents in index order rather than the 
natural order typical of traditional collections. Clustered collections
store documents in one `WiredTiger` file
ordered according to the index specification, instead of requiring a
separate index file for the default ``_id`` index.

Storing the collection's documents in index order can provide benefits 
for storage and performance compared to traditional collections and 
their related regular indexes.

Clustered collections are created with a :ref:`clustered index
<db.createCollection.clusteredIndex>`. The clustered index specifies the
order in which documents are stored.

To create a clustered collection, see
`clustered-collections-examples`.

> **Note:** Backward-Incompatible Feature

   You must drop clustered collections before you can downgrade to
   a version of MongoDB earlier than 5.3.

## Benefits

Clustered collections have the following benefits compared to
non-clustered collections:

- Faster queries on clustered collections without needing a secondary
  index, such as queries with range scans and equality comparisons on
  the clustered index key.

- Clustered collections have a lower storage size, which improves
  performance for queries and bulk inserts.

- Clustered collections can eliminate the need for a secondary :ref:`TTL
  (Time To Live) index <ttl-index>`.

  - A clustered index is also a TTL index if you specify the
    `expireAfterSeconds`
    field.

  - To be used as a TTL index, the ``_id`` field must be a supported
    date type. See `index-feature-ttl`.

  - If you use a clustered index as a TTL index, it improves document
    delete performance and reduces the clustered collection storage
    size.

- Clustered collections have additional performance improvements for
  inserts, updates, deletes, and queries.

  - All collections have an `_id index`.

  - A non-clustered collection stores the ``_id`` index separately from
    the documents. This requires two writes for inserts, updates, and
    deletes, and two reads for queries.
    
  - A clustered collection stores the index and the documents together
    in ``_id`` value order. This requires one write for inserts,
    updates, and deletes, and one read for queries.

## Behavior

Clustered collections store documents ordered by the :ref:`clustered
index <db.createCollection.clusteredIndex>` key value. The clustered 
index key must be ``{ _id: 1 }``. 

You can only have one clustered index in a collection because the
documents can be stored in only one order. Only collections with a
clustered index store the data in sorted order.

You can have a clustered index and add :term:`secondary indexes
<secondary index>` to a clustered collection. Clustered indexes differ
from secondary indexes:

- A clustered index can only be created when you create the collection.

- The clustered index keys are stored with the collection. The
  collection size returned by the `collStats` command
  includes the clustered index size.

Starting in MongoDB 6.0.7, if a usable clustered index exists,
the MongoDB query planner evaluates the clustered index against
secondary indexes in the query planning process. When a query uses
a clustered index, MongoDB performs a :term:`bounded collection scan`.

Prior to MongoDB 6.0.7, if a :term:`secondary index <secondary index>`
existed on a clustered collection and the secondary index was usable by
your query, the query planner selected the secondary index instead of the
clustered index by default. In MongoDB 6.1 and prior, to use the
clustered index, you must provide a hint because the :ref:`query
optimizer <query-plans-query-optimization>` does not automatically
select the clustered index.

### Index Size

.. |Clustered-collections| replace:: clustered collections

In |Clustered-collections| with only a default index on the ``_ìd`` 
field (no secondary indexes), the index size appears as zero because 
the collection does not require a separate index file.

## Limitations

- The clustered index key must be ``{ _id: 1 }``.

- You cannot transform a non-clustered collection to a clustered
  collection, or the reverse. Instead, you can:

  - Read documents from one collection and write them to another
    collection using an :ref:`aggregation pipeline
    <aggregation-pipeline-intro>` with an `$out` stage or
    a `$merge` stage.

  - Export collection data with `~bin.mongodump` and import the
    data into another collection with `~bin.mongorestore`.

- You cannot hide a clustered index. See :doc:`Hidden indexes
  </core/index-hidden>`.

- If there are secondary indexes for the clustered collection, the
  collection has a larger storage size. This is because secondary
  indexes on a clustered collection with large clustered index keys may
  have a larger storage size than secondary indexes on a non-clustered
  collection.

- Clustered collections may not be :ref:`capped collections
  <manual-capped-collection>`.

.. _clustered-collections-clustered-index-key-values:

## Set Your Own Clustered Index Key Values

By default, the :ref:`clustered index
<db.createCollection.clusteredIndex>` key values are the unique document
`object identifiers`.

You can set your own clustered index key values, which must
follow the standard constraints of
`the _id field`.

To optimize performance:

- Use sequentially increasing key values to improve insert performance.

- Set your index keys to be as small in size as possible.

  - A clustered index supports keys up to 8 MB in size, but a much
    smaller clustered index key is best.

  - Large keys increase the storage size of the clustered collection and
    its secondary indexes which decreases clustered collection performance.

> **Note:** 

   Randomly generated key values may decrease a clustered collection's
   performance. 

.. _clustered-collections-examples:

## Examples

### ``Create`` Example

The following `create` example adds a :ref:`clustered
collection <clustered-collections>` named ``products``:

code-examples/tested/command-line/mongosh/collections/clustered/create/run-command.snippet.run-command.js
   :language: javascript
   :copyable: true
   :category: usage example

In the example, `clusteredIndex`
specifies:

.. |clustered-index-name| replace:: ``"name": "products clustered key"``

- ``"key": { _id: 1 }``, which sets the clustered index key to the
  ``_id`` field.

- ``"unique": true``, which indicates the clustered index key value must
  be unique.

- |clustered-index-name|, which sets the clustered index name.

### ``db.createCollection`` Example

The following `db.createCollection()` example adds a
`clustered collection` named ``stocks``:

code-examples/tested/command-line/mongosh/collections/clustered/create/create-by-method.snippet.create-by-method.js
   :language: javascript
   :copyable: true
   :category: usage example

In the example, :ref:`clusteredIndex
<db.createCollection.clusteredIndex>` specifies:

.. |clustered-index-name| replace:: ``"name": "stocks clustered key"``

- ``"key": { _id: 1 }``, which sets the clustered index key to the
  ``_id`` field.

- ``"unique": true``, which indicates the clustered index key value must
  be unique.

- |clustered-index-name|, which sets the clustered index name.

.. _clustered-collections-index-example:

### Date Clustered Index Key Example

The following `create` example adds a clustered collection
named ``orders``:

code-examples/tested/command-line/mongosh/collections/clustered/date-key/create-orders.snippet.create-orders.js
   :language: javascript
   :copyable: true
   :category: usage example

In the example, :ref:`clusteredIndex
<db.createCollection.clusteredIndex>` specifies:

.. |clustered-index-name| replace:: ``"name": "orders clustered key"``

- ``"key": { _id: 1 }``, which sets the clustered index key to the
  ``_id`` field.

- ``"unique": true``, which indicates the clustered index key value must
  be unique.

- |clustered-index-name|, which sets the clustered index name.

The following example adds documents to the ``orders`` collection:

code-examples/tested/command-line/mongosh/collections/clustered/date-key/insert-orders.snippet.insert-orders.js
   :language: javascript
   :copyable: true
   :category: usage example

The ``_id`` `clusteredIndex` key stores the
order date.

If you use the ``_id`` field in a range query, performance is improved.
For example, the following query uses ``_id`` and `$gt` to
return the orders where the order date is greater than the supplied
date:

code-examples/tested/command-line/mongosh/collections/clustered/date-key/find-by-date.snippet.find-by-date.js
   :language: javascript
   :copyable: true
   :category: usage example

Example output:

```javascript
[
   {
      _id: ISODate( "2022-03-18T12:50:00.000Z" ),
      quantity: 1,
      totalOrderPrice: 10
   }
]
```

### Determine if a Collection is Clustered

To determine if a collection is clustered, use the
`listCollections` command:

```javascript
db.runCommand( { listCollections: 1 } )
```

For clustered collections, the output includes the
`clusteredIndex` details. For
example, the following output shows the details for the
``orders`` clustered collection:

```javascript
...
name: 'orders',
type: 'collection',
options: {
   clusteredIndex: {
      v: 2,
      key: { _id: 1 },
      name: 'orders clustered key',
      unique: true
   }
},
...
```

``v`` is the index version.
