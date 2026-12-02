.. _index-type-unique:

# Unique Indexes and Duplicate Values

.. dismissible-skills-card::
   :skill: Indexing Design Fundamentals
   :url: https://learn.mongodb.com/skills?openTab=indexes

A unique index ensures that the indexed fields do not store duplicate values,
and that a value appears at most once for a given field. A unique compound index
ensures that any given combination of the index key values appears at
most once. By default, MongoDB creates a unique index on the :ref:`_id
<document-id-field>` field during the creation of a collection.

.. |page-topic| replace:: :atlas:`create and manage unique indexes in the UI </atlas-ui/indexes>`

## Create a Unique Index

To create a unique index, use the `db.collection.createIndex()`
method with the ``unique`` option set to ``true``. 

```javascript
db.collection.createIndex( <key and index type specification>, { unique: true } )
```

.. _index-unique-index:

### Unique Index on a Single Field

For example, to create a unique index on the ``email`` field of the
``users`` collection, use the following operation in
`~bin.mongosh`:

code-examples/tested/command-line/mongosh/indexes/unique/create-1.js
   :language: javascript
   :category: usage example

### Unique Compound Index

You can also enforce a unique constraint on the combination of
index key values for a :ref:`compound index
<index-type-compound>`.

For example, to create a unique index on ``name``, ``email``,
and ``password`` fields of the ``users`` collection, use the
following operation in `~bin.mongosh`:

code-examples/tested/command-line/mongosh/indexes/unique/create-2.js
   :language: javascript
   :category: usage example

Create a unique compound `multikey` index
on ``email`` and ``name``:

code-examples/tested/command-line/mongosh/indexes/unique/create-3.js
   :language: javascript
   :category: usage example

The unique index permits the insertion of the following documents into
the collection since the index enforces uniqueness for the
*combination* of ``email`` and ``name`` values:

code-examples/tested/command-line/mongosh/indexes/unique/insert-1.js
   :language: javascript
   :category: usage example

Even though both documents have ``"catelyn@gameofthron.es"`` in their ``email`` arrays,
the operation succeeds because the *combination* of each email value with the ``name``
field is unique.

.. seealso::

   - `unique-separate-documents`
   - `unique-index-and-missing-field`

## Behavior

.. _unique-index-restrictions:

### Restrictions

MongoDB cannot create a `unique index` on the
specified index field(s) if the collection already contains data that
would violate the unique constraint for the index.

To convert an existing non-unique index to a unique index, see
`index-convert-to-unique`.

You cannot specify a unique constraint on a :ref:`hashed
index <index-type-hashed>`.

### Building Unique Index on Replica Sets and Sharded Clusters

For replica sets and sharded clusters, using a :ref:`rolling procedure
<index-build-on-replica-sets>` to create a unique index
requires that you stop all writes to the collection during the
procedure. If you cannot stop all writes to the collection during the
procedure, do not use the rolling procedure. Instead, to build your 
unique index on the collection you must either:

- Run ``db.collection.createIndex()`` on the primary for a
  replica set
- Run ``db.collection.createIndex()`` on the `~bin.mongos` 
  for a sharded cluster
 
.. _unique-separate-documents:

### Unique Constraint Across Separate Documents

The unique index prevents different documents in the collection from
having the same value for the indexed key.

Because the constraint applies to separate documents, for a unique
`multikey` index, a document may have array
elements that result in repeating index key values as long as the index
key values for that document do not duplicate those of another
document. In this case, the repeated index entry is inserted into the
index only once.

For example, create a unique compound multikey index on ``email`` and ``name``:

code-examples/tested/command-line/mongosh/indexes/unique/create-3.js
   :language: javascript
   :category: usage example

The unique index permits the insertion of the following document into
the collection if no other document in the collection has an index key
value of ``{ "email": "arya@winterfell.com", "name": null }``.

code-examples/tested/command-line/mongosh/indexes/unique/insert-2.js
   :language: javascript
   :category: usage example

.. _unique-index-and-missing-field:

### Missing Document Field in a Unique Single-Field Index

If a document has a ``null`` or missing value for the indexed field in a unique
single-field index, the index stores a ``null`` value for that document.
Because of the unique constraint, a single-field unique index can only
contain one document that contains a ``null`` value in its index entry. If there is
more than one document with a ``null`` value in its index entry, the index
build fails with a duplicate key error.

For example, a collection has a unique single-field index on ``email``:

code-examples/tested/command-line/mongosh/indexes/unique/create-4.js
   :language: javascript
   :category: usage example

The unique index allows the insertion of a document without the
``email`` field if the collection does not already contain a document
missing the ``email`` field:

code-examples/tested/command-line/mongosh/indexes/unique/insert-3.js
   :language: javascript
   :category: usage example

However, you cannot insert a second document without the ``email``
field if the collection already contains a document missing the
``email`` field. A second
operation that attempts to insert another document without the ``email`` field
fails to insert the document because of the violation of the unique constraint
on ``email`` field.

.. _unique-partial-indexes:

### Unique Partial Indexes

If you use both the ``partialFilterExpression`` and a unique
constraint, the unique constraint only applies to documents that
meet the filter expression. For an example, see
`partial-index-with-unique-constraints`.

.. _sharded-clusters-unique-indexes:

### Sharded Clusters and Unique Indexes

A sharded cluster enforces a unique constraint across shards only when
the unique index is on the shard key or includes the shard key as a
`prefix`. You cannot specify a unique
constraint on a `hashed index`.

To learn about the restrictions that apply to unique indexes on
sharded collections, and how to maintain uniqueness on a field that is
not your shard key, see
`manual-maintain-uniqueness-sharded`.

### Sparse and Non-Sparse Unique Indexes

Starting in MongoDB 5.0, `unique sparse` 
and `unique non-sparse` indexes with the same 
`key pattern` can exist on a single collection.

### Unique and Sparse Index Creation

This example creates multiple indexes with the same key pattern and 
different ``sparse`` options:

code-examples/tested/command-line/mongosh/indexes/sparse/create-5.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/sparse/create-6.js
   :language: javascript
   :category: usage example

### Basic and Sparse Index Creation

You can also create basic indexes with the same key pattern with and 
without the sparse option:

code-examples/tested/command-line/mongosh/indexes/sparse/create-7.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/sparse/create-8.js
   :language: javascript
   :category: usage example

### Basic and Unique Indexes With Duplicate Key Patterns

Basic and unique indexes can exist with the same
`key pattern`.

For example, you can create both of the following indexes that use the same key
pattern:

code-examples/tested/command-line/mongosh/indexes/unique/create-5.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/unique/create-6.js
   :language: javascript
   :category: usage example

.. toctree::
   :titlesonly: 

   Create Single-Field </core/index-unique/create>
   Create Compound </core/index-unique/create-compound>
   Convert to Unique </core/index-unique/convert-to-unique>
