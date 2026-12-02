.. _index-type-multi-key:
.. _index-type-multikey:

# Multikey Indexes

Multikey indexes collect and sort data from fields containing array
values. These indexes improve performance for queries on array fields.

You do not need to explicitly specify an index as multikey. If you
create an index on a field that contains an array value, MongoDB automatically creates the index as a multikey index.

For each distinct value in the array, MongoDB creates a separate entry
in the index, and each entry points back to the same document. As a
result, a single document can have multiple entries in a multikey index.
If an array contains multiple instances of the same value, the index
only includes one entry for the value.

MongoDB can create multikey indexes over arrays that hold both scalar
values (for example, strings and numbers) and embedded documents.

To create a multikey index, use the following prototype:

```javascript
db.<collection>.createIndex( { <arrayField>: <sortOrder> } )
```

This image shows a multikey index on the ``addr.zip`` field:

.. |page-topic| replace:: :atlas:`create and manage multikey indexes in the UI </atlas-ui/indexes>`

## Use Cases

If your application frequently queries a field that contains an array
value, a multikey index improves performance for those queries.

For example, documents in a ``movies`` collection contain a
``genres`` field: an array of genres associated with each movie.
You regularly query movies that have specific genres, such as
finding all movies that are both ``Drama`` and ``Action``.

You can create an index on the ``genres`` field to improve
performance for this query. Because ``genres`` contains an array
value, MongoDB stores the index as a multikey index.

## Get Started

To create a multikey index, see:

- `index-create-multikey-scalar`
- `index-create-multikey-embedded`

## Details

This section describes technical details and limitations for multikey
indexes.

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Queries on Fields That Become Multikey

Starting in MongoDB 9.0, if an indexed field becomes a multikey field while a 
query that references the field is running, the query might fail with a 
``QueryKilledError``. An indexed field becomes multikey when you insert or 
update a document so the field contains an array value.

If your query fails with this error, re-run the query after the insert or 
update operation completes.

### Index Bounds

The bounds of an index scan define the parts of an index to search
during a query. The computation of multikey index bounds follows special
rules. For details, see `indexes-multikey-bounds`.

### Unique Multikey Indexes

In a `unique` multikey index, a document may
have array elements that result in repeating index key values as long as
the index key values for that document do not duplicate those of another
document.

To learn more and see an example of this behavior, see
`unique-separate-documents`.

.. _compound_multikey_indexes:

### Compound Multikey Indexes

In a `compound` multikey index, each indexed
document can have *at most* one indexed field whose value is an array.
Specifically:

- You cannot create a compound multikey index if more than one field in
  the index specification is an array. 

- If a compound multikey index already exists, you cannot insert a
  document that would violate this restriction.

For example, you can create a compound multikey index ``{ genres: 1, year: 1
}`` on the ``movies`` collection because for each document, only one field
indexed by the compound multikey index is an array. No document contains array
values for both ``genres`` and ``year`` fields.

However, after you create the compound multikey index, if you attempt
to insert a document where both ``genres`` and ``year``
fields are arrays, the insert fails.

### Sorting

When you sort based on an array field that is indexed with a :ref:`multikey index
<index-type-multikey>`, the query plan includes an :term:`in-memory sort` stage unless
both of the following are true:

- The index `boundaries` for
  all sort fields are ``[MinKey, MaxKey]``.

- No boundaries for any multikey-indexed field have the same path prefix
  as the sort pattern.

### Shard Keys

You cannot specify a multikey index as a shard key index.

However, if the shard key index is a :ref:`prefix
<compound-index-prefix>` of a compound index, the compound index may
become a compound *multikey* index if one of the trailing keys (that are
not part of the shard key) indexes an array.

### Hashed Indexes

`Hashed indexes` cannot be multikey.

.. _multikey-covered-queries:

### Covered Queries

Multikey indexes can cover queries when these conditions are met:

- The query does not return the array field (meaning the array is not
  included in the query projection). This means that to cover a query,
  the multikey index must be :ref:`compound
  <compound_multikey_indexes>`.

- The query does not include `$elemMatch`.

- The query meets all other :ref:`covered query requirements
  <covered-queries>`.

For example, the following operation creates a compound multikey index on the
``movies`` collection on the ``genres`` and ``title`` fields:

code-examples/tested/command-line/mongosh/indexes/multikey/compound-multikey.js
   :language: javascript
   :category: usage example

The preceding index is multikey because the ``genres`` field contains
array values.

The index covers these queries:

code-examples/tested/command-line/mongosh/indexes/multikey/query-1.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/multikey/query-2.js
   :language: javascript
   :category: usage example

The index does not cover the following query because the projection
contains the ``genres`` array field:

code-examples/tested/command-line/mongosh/indexes/multikey/query-3.js
   :language: javascript
   :category: usage example

### Query on an Array Field as a Whole

When a query specifies an :ref:`exact match for an array as a whole
<array-match-exact>`, MongoDB uses the multikey index to locate
documents that contain the first element of that array. However, it cannot
match the entire array using the index alone. MongoDB then fetches the
candidate documents and filters them to return only those whose array
exactly matches the query array.

For example, the following operation creates a multikey index on the ``movies``
collection on the ``genres`` field:

code-examples/tested/command-line/mongosh/indexes/multikey/array-field.js
   :language: javascript
   :category: usage example

The following query looks for documents where the ``genres`` field is
the array ``[ "Drama" ]``:

code-examples/tested/command-line/mongosh/indexes/multikey/query-4.js
   :language: javascript
   :category: usage example

MongoDB can use the multikey index to find documents that have ``"Drama"`` at
any position in the ``genres`` array. Then, MongoDB retrieves these
documents and filters for documents whose ``genres`` array equals the
query array ``[ "Drama" ]``.

### $expr

The `$expr` operator does not support multikey indexes.

## Learn More

- To learn how MongoDB combines multikey index bounds to improve
  performance, see `indexes-multikey-bounds`.

- To learn how to query array fields, see:

  - `read-operations-arrays`
  - `array-match-embedded-documents`

.. toctree::
   :titlesonly:
   :hidden:

   Create on Array Field </core/indexes/index-types/index-multikey/create-multikey-index-basic>
   Embedded Array Field </core/indexes/index-types/index-multikey/create-multikey-index-embedded>
   Bounds </core/indexes/index-types/index-multikey/multikey-index-bounds>
