==============================

# $unionWith (aggregation stage)

## Definition

.. pipeline:: $unionWith

   .. versionchanged:: 8.0

   Combines two aggregations into a single result set. ``$unionWith``
   outputs the combined result set (including duplicates) to the next
   stage.

   The order in which the combined result set documents are output is
   unspecified.

## Syntax

The ``$unionWith`` stage has the following syntax:

```javascript
{ $unionWith: { coll: "<collection>", pipeline: [ <stage1>, ... ] } }
```

To include all documents from the specified collection without any
processing, you can use the simplified form:

```javascript
{ $unionWith: "<collection>" }  // Include all documents from the specified collection
```

The ``$unionWith`` stage takes a document with the following fields:

  :header-rows: 1
  :widths: 10 10 20

  * - Field
    - Necessity
    - Description

  * - `coll`

    - Required if ``pipeline`` is omitted. Otherwise optional.

    - ..  _unionWith-coll:

      The collection or view whose `pipeline`
      results you want to include in the result set.

      If you omit the ``coll`` field, you must specify a ``pipeline``
      field with a first stage of `$documents`.

  * - `pipeline`

    - Required if ``coll`` is omitted. Otherwise optional.

    - ..  _unionWith-pipeline:

      An aggregation pipeline to apply to the input documents.

      - If you specify ``coll``, the pipeline applies to the documents
        in ``coll``.

      - If you omit ``coll``, the pipeline applies to the documents in
        the pipeline's ``$documents`` stage. For an example, see
        `unionWith-example-specified-docs`.

      The pipeline cannot include the `$out` and
      `$merge` stages. Starting in v6.0, the ``pipeline``
      can contain the :atlas:`{+fts+} </atlas-search>`
      `$search` stage as the first stage inside the pipeline.
      To learn more, see `fts-unionwith-behavior`.

The `$unionWith` operation would correspond to the following
SQL statement:

```sql
SELECT *
FROM Collection1
WHERE ...
UNION ALL
SELECT *
FROM Collection2
WHERE ...
```

## Considerations

.. _unionWith-duplicate-results:

### Duplicate Results

The combined results from the previous stage and the
`$unionWith` stage can include duplicates.

For example, the following aggregation combines the ``title`` field
projection results from two queries on the ``movies`` collection. The
result set contains duplicates:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/duplicates.snippet.union-with-duplicates.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/duplicates-output.sh
   :language: javascript
```

To remove the duplicates, you can include a `$group` stage to
group by the ``title`` field. The result set no longer contains
duplicates:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/remove-duplicates.snippet.remove-duplicates.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/remove-duplicates-output.sh
   :language: javascript
```

### Collation

If the `db.collection.aggregate()` includes a ``collation``
document, the operation uses that collation and ignores any other
collations.

If the `db.collection.aggregate()` does not include a
``collation`` document, the `db.collection.aggregate()` method
uses the collation for the top-level collection/view on which the
`db.collection.aggregate()` is run:

- If the `$unionWith coll` is a collection, its
  collation is ignored.

- If the `$unionWith coll` is a :ref:`view
  <views-landing-page>`, then its collation must match that of the
  top-level collection/view. Otherwise, the operation errors.

.. _fts-unionwith-behavior:

### {+fts+} Support

Starting in MongoDB 6.0, you can specify the :atlas:`{+fts+}
</atlas-search>` `$search` or `$searchMeta` stage
in the ``$unionWith`` pipeline to search collections on the Atlas
cluster. The `$search` or the `$searchMeta` stage
must be the first stage inside the ``$unionWith`` pipeline.

To see an example of `$unionWith` with `$search`,
see the {+fts+} tutorial :atlas:`Run a {+fts+} $search Query
Using $unionWith </atlas-search/tutorial/search-with-unionwith/>`.

.. _unionWith-example-namespaces-in-subpipelines:

### Namespaces in Subpipelines

Starting in MongoDB 8.0, namespaces in subpipelines within ``$lookup``
and ``$unionWith`` are validated to ensure the correct use of ``from``
and ``coll`` fields:

- For ``$lookup``, omit the ``from`` field if you use a subpipeline with
  a stage which doesn't require a specified collection. For example, a
  `$documents` stage.
- Similarly, for ``$unionWith``, omit the ``coll`` field.

Unchanged behavior:

- For a ``$lookup`` that starts with a stage for a collection, for
  example a `$match` or `$collStats` subpipeline,
  you must include the ``from`` field and specify the collection.
- Similarly, for ``$unionWith``, include the ``coll`` field and specify
  the collection.

### Restrictions

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      Create Movie Reports from the Union of Movie Data

      The following examples use the `$unionWith` stage to
      combine data and return results from the ``movies`` collection.

      Report 1: All Movies by Category and Year

      The following aggregation creates a movie report that lists movies
      by category. The pipeline uses `$unionWith` to combine
      documents from the ``movies`` collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/report-by-category.snippet.report-by-category.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/report-by-category-output.sh
            :language: javascript

      Specifically, the aggregation pipeline uses:

      - A `$match` stage to select movies released before
        ``1910``.

      - A `$set` stage to add a ``category`` field with the
        value ``Early Cinema``.

      - A `$unionWith` stage to combine documents from the
        ``movies`` collection, filtered to movies with a ``runtime``
        greater than ``1000`` and tagged with the ``Long Runtime``
        category.

      - A `$project` stage to return only the ``title``,
        ``year``, and ``category`` fields.

      - A `$sort` stage to sort by the ``category``, the
        ``year``, and the ``title``.

      Report 2: Aggregated Runtime by Genre

      The following aggregation creates a movie report that lists the
      total runtime per genre. The pipeline uses `$unionWith`
      to combine documents from the ``movies`` collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/runtime-by-genre.snippet.runtime-by-genre.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/runtime-by-genre-output.sh
            :language: javascript

      - The `$match` and `$unionWith` stages retrieve
        documents from the ``movies`` collection into the pipeline.

      - The `$group` stage groups by the ``genres`` field and
        uses :group:`$sum` to calculate the total ``runtime`` per
        ``genres`` value.

      - The `$sort` stage orders the documents by descending
        ``totalRuntime``.

      .. _unionWith-example-specified-docs:

      Create a Union with Specified Documents

      You can use ``$unionWith`` to perform a union with documents that you
      specify in the ``pipeline`` field. When you specify a
      `$documents` stage in the ``pipeline`` field, you perform a
      union with documents that aren't stored in a separate collection.

      The following ``$unionWith`` operation performs a union with documents
      specified in the ``pipeline`` `$documents` field:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/specified-documents.snippet.specified-documents.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/unionWith/specified-documents-output.sh
            :language: javascript

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$unionWith``

         .. replacement:: method-name-and-link

            `UnionWith() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.UnionWith.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            combines movies with a ``Metacritic`` score of ``100``
            from the ``sample_mflix.movies`` collection with movies
            matching the same criteria:

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/UnionWith.snippet.union-with.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/UnionWithOutput.txt
            :language: json

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$unionWith`` 

         .. replacement:: stage-specific-info
         
         .. replacement:: method-description

            combines the incoming documents from the ``sample_mflix.movies`` collection
            with the ``movie`` documents in the ``sample_mflix.movies`` collection

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start unionWith
         :end-before: //end unionWith
         :language: javascript
         :dedent: 2
