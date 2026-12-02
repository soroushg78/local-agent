.. _index-type-text:
.. _index-feature-text:

# Text Indexes on Self-Managed Deployments

> **Note:** 
   
   MongoDB offers an improved full-text search solution, :atlas:`{+fts+} 
   </atlas-search/>`, and vector search solution, :atlas:`{+avs+} 
   </atlas-vector-search/vector-search-overview/>`. We recommend using 
   `{+fts+} indexes` or :ref:`{+avs+} indexes
   <avs-types-vector-search>`  instead of text indexes. 

Text indexes support `$text` `queries` on fields that 
contain string content. They also support :ref:`aggregation expressions 
<qe-aggregation-operators>` for encrypted string fields in :ref:`{+qe+} 
<qe-manual-feature-qe>` enabled collections. Text indexes improve performance 
when you search for specific words or strings within string content. 

A collection can have only **one** text index, but that index may include
multiple fields.

To create a text index, use the following prototype:

```javascript
db.<collection>.createIndex(
   {
      <field1>: "text",
      <field2>: "text",
      ...
   }
)
```

## Support for the $text Operator

Text indexes support `$text` query operations on on-premises 
deployments. To use ``$text``, you must create a text index.

## $encStr Support

Text indexes support `aggregation expressions`
for fields in {+qe+} collections with prefix, suffix, or substring queries
enabled. A text index is required to use the `$encStrNormalizedEq`
expression.

## Use Cases

An online shop's ``clothing`` collection has a ``description`` field that 
contains a string of text describing each item. To find clothes made of 
``"silk"``, create a text index on ``description`` and run a
``$text`` query for ``"silk"``. The search returns all documents
mentioning ``"silk"`` in ``description``.

## Get Started

To learn how to create and use text indexes, see:
  
- :ref:`<create-text-index>`
- :ref:`<create-wildcard-text-index>`
- :ref:`<specify-default-text-index-language>`
- `limit-entries-scanned`

## Details

This section describes text index details.

### Compound Text Indexes

In a compound index with a text index key and other key types,
only the text index field determines whether the index references
a document. Other keys do not affect document references.

### Covered Queries

Text indexes can't `cover a query`.

### ``sparse`` Property

Text indexes are always `sparse`.
MongoDB ignores the ``sparse`` option when creating text indexes.

MongoDB does not add a text index entry for documents that lack
the text index field, have null values, or have empty arrays.

.. _text-index-storage-requirements:

### Storage Requirements and Performance Costs

Text indexes have these storage and performance characteristics:

- Text indexes can consume significant RAM. They contain one
  index entry for each unique stemmed word in each indexed field
  for each document.

- Building a text index is similar to building a large
  `multikey index` but takes longer
  than building an ordered (scalar) index on the same data.

- When building large text indexes, ensure sufficient file
  descriptor limits. See `recommended settings`.

- Text indexes impact write performance because MongoDB must add
  an index entry for each unique stemmed word in each indexed
  field of new documents.

- Text indexes store individual words, not multi-word strings or
  word proximity information. Queries with multiple words run
  faster when the entire collection fits in RAM.

## Learn More

- To learn more about text indexes, see: 
  
  - :ref:`<control-text-search-results>`
  - :ref:`<text-index-properties>`
  - :ref:`<text-index-restrictions>`
  - :ref:`<text-index-versions>`
  
- For ``$text`` query examples, see the `$text reference page`.
  
- For sample ``$text`` operations in aggregation pipelines, see
  :ref:`<text-agg>`.

.. toctree::
   :titlesonly:
   :hidden:

   Create </core/indexes/index-types/index-text/create-text-index>
   Create a Wildcard </core/indexes/index-types/index-text/create-wildcard-text-index>
   Specify Language </core/indexes/index-types/index-text/specify-text-index-language>
   Assign Weights </core/indexes/index-types/index-text/control-text-search-results>
   Limit Entries </core/indexes/index-types/index-text/limit-number-of-items-scanned-for-text-search>
   Properties </core/indexes/index-types/index-text/text-index-properties>
   Restrictions </core/indexes/index-types/index-text/text-index-restrictions>
   Versions </core/indexes/index-types/index-text/text-index-versions>
