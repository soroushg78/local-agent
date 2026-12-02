=========================

# $sort (aggregation stage)

## Definition

.. pipeline:: $sort

   Sorts all input documents and returns them to the pipeline in sorted
   order.

## Compatibility

.. |operator-method| replace:: ``$sort``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

``$sort`` has the following form:

```javascript
{ $sort: { <field1>: <sort order>, <field2>: <sort order> ... } }
```

``$sort`` takes a document that specifies the fields to
sort by and their sort order. ``<sort order>`` can have one
of the following values:

When sorting on multiple fields, ``$sort`` evaluates sort order from
left to right. Documents are first sorted by ``<field1>``, then
documents with the same ``<field1>`` value are sorted by
``<field2>``.

## Behavior

### Performance

.. |stage| replace:: ``$sort``

|stage| is a blocking stage, which causes the pipeline to wait for all
input data to be retrieved for the blocking stage before processing the
data. A blocking stage may reduce performance because it reduces
parallel processing for a pipeline with multiple stages. A blocking
stage may also use substantial amounts of memory for large data sets.

### Limits

- You can sort on a maximum of 32 keys.
- Providing a sort pattern with duplicate fields causes an error. 

.. _sort-aggregation-consistent-sorting:

### Sort Consistency

MongoDB does not store documents in a collection in a particular order.
When sorting on a field which contains duplicate values, documents
containing those values may be returned in any order.

The ``$sort`` operation is not a "stable sort," which means that documents
with equivalent sort keys are not guaranteed to remain in the same relative
order in the output as they were in the input.

If the field specified in the sort criteria does not exist in two documents, then
the value on which they are sorted is the same. The two documents may be returned
in any order.

If consistent sort order is desired, include at least one field in your
sort that contains unique values. The easiest way to guarantee this is
to include the ``_id`` field in your sort query.

Consider the ``movies`` collection in the ``sample_mflix`` sample
dataset. The following command sorts movies released in 1925 or 1926
by ``year`` in ascending order:

code-examples/tested/command-line/mongosh/aggregation/stages/sort/sort-by-year.snippet.sort-by-year.js
   :language: javascript
   :copyable: true
   :category: usage example

Because the ``year`` field has duplicate values for ``1925`` and
``1926``, documents with the same value may sort differently across
executions. For example, two runs of the previous command produce
different orderings:

code-examples/tested/command-line/mongosh/aggregation/stages/sort/sort-by-year-ordering-1-output.sh
   :language: javascript
   :copyable: false

code-examples/tested/command-line/mongosh/aggregation/stages/sort/sort-by-year-ordering-2-output.sh
   :language: javascript
   :copyable: false

An operation sorts values for ``year`` in ascending order, but the order
of the documents containing duplicate values for ``year`` is not the
same. For example, duplicate values for ``1925`` and ``1926``. 

To achieve a *consistent sort*, add a field that contains only
unique values to the sort. The following command sorts on both the
``year`` field and the ``_id`` field:

code-examples/tested/command-line/mongosh/aggregation/stages/sort/sort-by-year-and-id.snippet.sort-by-year-and-id.js
   :language: javascript
   :copyable: true
   :category: usage example

The ``_id`` field always contains unique values and the sort
order is consistent for multiple sort executions.

### Sort by an Array Field

When MongoDB sorts documents by an array-value field, the :term:`sort
key` depends on whether the sort is ascending or descending:

- In an ascending sort, the sort key is the lowest value in the array.
- In a descending sort, the sort key is the highest value in the
  array.

The query filter does not affect sort key selection.

For example, consider these documents from the ``movies`` collection
in the ``sample_mflix`` sample dataset:

```javascript
{
  _id: ObjectId("573a1395f29313caabce166c"),
  title: "The Comancheros",
  genres: [ "Action", "Western", "Adventure" ]
}
{
  _id: ObjectId("573a1391f29313caabcd8521"),
  title: "The Son of the Sheik",
  genres: [ "Adventure", "Drama" ]
}
```

The following queries sort the documents by the ``genres`` field in
ascending and descending order:

code-examples/tested/command-line/mongosh/aggregation/stages/sort/array-sort-asc.snippet.array-sort-asc.js
   :language: javascript
   :copyable: true
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/stages/sort/array-sort-desc.snippet.array-sort-desc.js
   :language: javascript
   :copyable: true
   :category: usage example

Both of the preceding queries return ``The Comancheros`` first because
``Action`` and ``Western`` are the lowest and highest entries in its
``genres`` array, respectively.

### Filter and Sort by an Array Field

When you filter and sort by a field that contains an array, the filter
does not affect the value used as the :term:`sort key`. The sort
always considers all array values as potential sort keys.

For example, the following query finds movies whose ``genres`` array
includes ``"Drama"`` or ``"Western"`` and sorts the results by
``genres`` in ascending order:

code-examples/tested/command-line/mongosh/aggregation/stages/sort/array-filter-sort.snippet.array-filter-sort.js
   :language: javascript
   :copyable: true
   :category: usage example

The sort is ascending. The sort key is the first value in the ``genres`` array
when sorted alphabetically:

- In ``The Comancheros``, the first ``genres`` element is ``Action``.
  This value is used as the sort key even though it does not match the
  filter ``{ genres: { $in: [ "Drama", "Western" ] } }``.

- In ``The Son of the Sheik``, the first ``genres`` element is ``Adventure``. 
  Similarly, this operation uses ``Adventure``  as the sort key even though it 
  does not match the filter.

The query returns ``The Comancheros`` first.

> **Note:** Sort only by Matched Values

   To only consider matched values as potential sort keys, you can
   generate a new field containing the matched values and sort on that
   field. For more information, see these pipeline stages and
   expressions:

   - `$addFields`
   - `$filter`

.. _sort-and-memory:

### $sort Operator and Memory

.. _sort-limit-sequence:

### $sort and $limit Memory Optimization

When a `$sort` precedes a `$limit` and there are no
intervening stages that modify the number of documents, the optimizer can
coalesce the `$limit` into the `$sort`. This allows
the `$sort` operation to only
maintain the top ``n`` results as it progresses, where ``n`` is the
specified limit, and ensures that MongoDB only needs to store ``n`` items in memory.
This optimization still applies when ``allowDiskUse`` is ``true`` and
the ``n`` items exceed the :ref:`aggregation memory limit
<agg-memory-restrictions>`.

Optimizations are subject to change between releases.

.. _sort-memory-limit:

### $sort and Memory Restrictions

Pipeline stages that require more than 100 megabytes of memory to execute write 
temporary files to disk by default. These temporary files last for the duration 
of the pipeline execution and can influence storage space on your instance.

Individual ``find`` and ``aggregate`` commands can override the 
:parameter:`allowDiskUseByDefault` parameter by either:

- Using ``{ allowDiskUse: true }`` to allow writing temporary files out 
  to disk when ``allowDiskUseByDefault`` is set to ``false``

- Using ``{ allowDiskUse: false }`` to prohibit writing temporary files
  out to disk when ``allowDiskUseByDefault`` is set to ``true``

> **Note:** 

   .. include:: /includes/fact-atlas-enable-autoscaling.rst

For additional details, see `agg-pipeline-limits`.

### $sort Index Use

The ``$sort`` operator can use an index when it is the first
stage in a pipeline or is preceded only by a `$match`
stage.

When you use ``$sort`` on a sharded cluster, each shard
sorts its result documents using an index where available. Then the
`~bin.mongos` or one of the shards performs a streamed merge
sort.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. _sort-pipeline-asc-desc:

      Ascending and Descending Sort

      For each sort field, set the value to ``1`` for ascending or
      ``-1`` for descending. For example:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/sort/sort-multi-field.snippet.sort-multi-field.js
         :language: javascript
         :copyable: true
         :category: usage example

      This operation sorts documents in the ``movies`` collection
      descending by ``year``, then ascending by ``title``, and returns
      the first five results.

      .. _bson_sort_order:

      .. include:: /includes/fact-sort-order.rst

      For details on the comparison/sort order for specific types, see
      `bson-types-comparison-order`.

      .. _sort-pipeline-metadata:

      Text Score Metadata Sort

      .. include:: /includes/text-search-legacy-atlas-section.rst

      The following example uses the ``movies`` collection in the
      ``sample_mflix`` sample dataset. Before running it, create a
      text index on the ``plot`` field:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/sort/create-text-index.snippet.create-text-index.js
         :language: javascript
         :copyable: true
         :category: usage example

      For a pipeline that includes `$text`, you can sort by
      descending relevance score using the :expression:`{ $meta: "textScore"
      } <$meta>` expression. In the ``{ <sort-key> }`` document, set the
      `{ $meta: "textScore" }` expression to an arbitrary
      field name. The field name is ignored by the query system. For example:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/sort/text-score-sort.snippet.text-score-sort.js
         :language: javascript
         :copyable: true
         :category: usage example

      This operation matches documents with ``$text``, then sorts
      descending by ``"textScore"`` metadata and by ``year``, and
      returns the first five results. The ``score`` field name in the
      sort document is ignored by the query system. The projection doesn't
      include the ``"textScore"`` metadata and does not return the
      metadata as part of the matching documents. See
      `$meta` for more information.

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$sort``

         .. replacement:: method-name-and-link

            `Sort() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Sort.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            first filters for ``Movie`` documents where ``Metacritic``
            equals ``100``, then sorts the results in descending order
            by the ``Year`` field and ascending order by the
            ``Title`` field:

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/Sort.snippet.sort.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/SortOutput.txt
            :language: json
            :visible: false

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$sort`` 

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            sorts the input ``movie`` documents first in descending order by the ``year``
            field, and then in ascending order by the ``title`` field

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start sort
         :end-before: //end sort
         :language: javascript
         :dedent: 2

## Learn More

For full aggregation examples that use ``$sort``, see
`aggregation-complete-examples`.
