==========================

# $match (aggregation stage)

.. dismissible-skills-card::
   :skill: Fundamentals of Data Transformation
   :url: https://learn.mongodb.com/skills?openTab=aggregation

## Definition

.. pipeline:: $match

   Filters documents based on a specified :term:`query predicate`.
   Matched documents are passed to the next pipeline stage.

## Compatibility

.. |operator-method| replace:: ``$match``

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

```javascript
{ $match: { <query predicate> } }
```

The syntax for the ``$match`` query predicate is identical to the syntax
used in the `query` argument of a
`~db.collection.find()` command.

## Behavior

### Pipeline Optimization

- Place the `$match` as early in the aggregation
  :term:`pipeline` as possible. Because `$match` limits
  the total number of documents in the aggregation pipeline,
  earlier `$match` operations minimize the amount of
  processing down the pipe.

- If you place a `$match` at the very beginning of a
  pipeline, the query can take advantage of :term:`indexes
  <index>` like any other `db.collection.find()`
  or `db.collection.findOne()`.

### Expressions in Query Predicates

To include `expressions` in a query
predicate, use the `$expr` operator.

### 0, Null, False or Missing Values

A ``$match`` stage filters out a document from pipeline results if one
of the following conditions applies:

- The ``$match`` query predicate returns a ``0``, ``null``, or ``false``
  value on that document.
- The ``$match`` query predicate uses a field that is missing from
  that document.

### Restrictions

- You cannot use `$where` in a ``$match`` stage.

- You cannot use `$near` or `$nearSphere` in a ``$match``
  stage. As an alternative, you can either:

  - Use the `$geoNear` stage instead of the `$match`
    stage.

  - Use the `$geoWithin` query predicate operator with
    `$center` or `$centerSphere` in the `$match`
    stage.

- To use `$text` in a `$match` stage, the
  `$match` stage has to be the first stage of the pipeline.

  .. include:: /includes/extracts/views-unsupported-text-search.rst

  .. include:: /includes/text-search-legacy-atlas-section.rst

### Filter Data on Atlas by Using {+fts+}

For data stored in :atlas:`{+atlas+} </>`,
you can use the :atlas:`{+fts+} </atlas-search>`
`compound-ref` operator ``filter`` option to match or filter
documents when running `$search` queries. Running
`$match` after `$search` is less performant
than running `$search` with the `compound-ref`
operator ``filter`` option.

To learn more about the ``filter`` option, see `compound-ref`
in the Atlas documentation.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      Equality Match

      The following operation uses `$match` to perform an
      equality match on the ``rated`` field. The ``runtime`` filter
      limits the result to a small, representative set:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/match/equality-match.snippet.equality-match.js
         :language: javascript
         :category: usage example

      The `$match` selects the documents where the ``rated``
      field equals ``"TV-PG"`` and ``runtime`` is greater than ``1000``.

      .. _match-perform-a-count:

      Perform a Count

      The following example selects documents to process using the
      `$match` pipeline operator and then pipes the results
      to the `$group` pipeline operator to compute a count of
      the documents:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/match/count.snippet.count.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/match/count-output.sh
            :language: javascript

      In the aggregation pipeline, `$match` selects the
      documents where either the ``runtime`` is greater than ``1000``
      or the ``year`` is earlier than ``1910``. These documents are
      then sent to the `$group` to perform a count.

      Match Array Elements

      To filter documents based on elements in an array field,
      use the `$elemMatch` operator in the query predicate
      of the ``$match`` stage:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/match/elem-match.snippet.elem-match.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/match/elem-match-output.sh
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

            ``$match``

         .. replacement:: method-name-and-link

            `Match() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Match.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            matches all ``Movie`` documents where the ``Title`` field is
            equal to ``"The Godfather"``:

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/Match.snippet.match.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/MatchOutput.txt
            :language: json

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst
      
      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$match`` 
        
         .. replacement:: stage-specific-info

         .. replacement:: method-description

            matches all ``movie`` documents where the ``title`` field is equal to
            ``"The Shawshank Redemption"``

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start match
         :end-before: //end match
         :language: javascript
         :dedent: 2

## Learn More

Refer to the `aggregation-complete-examples` for more information
and use cases on aggregation.
