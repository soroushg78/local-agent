===========================

# $lookup (aggregation stage)

.. dismissible-skills-card::
   :skill: Relational to Document Model
   :url: https://learn.mongodb.com/skills?openTab=data%20modeling

## Definition

.. pipeline:: $lookup

   .. versionchanged:: 8.0

   Performs a left outer join to a collection in the *same* database to
   filter in documents from the foreign collection for processing. The
   `$lookup` stage adds a new array field to each input
   document. The new array field contains the matching documents from
   the foreign collection. The `$lookup` stage passes these
   reshaped documents to the next stage.

   Starting in MongoDB 5.1, you can use `$lookup` with sharded
   collections.

   To combine elements from two different collections, use the
   `$unionWith` pipeline stage.

   .. important::

      ``$lookup`` performance, as with any other query performance,
      depends on the operation type and whether the foreign field is
      indexed. Unindexed or correlated-subquery ``$lookup`` operations
      on large collections can slow down query performance. To reduce
      reliance on ``$lookup``, consider an :ref:`embedded data model
      <data-modeling-embedding>` to store related data in a single
      collection.

      For details on ``$lookup`` performance by operation type, see
      `lookup-performance-considerations`.

## Compatibility

.. |operator-method| replace:: ``$lookup``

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

The `$lookup` stage syntax:

```none
{
   $lookup:
     {
       from: <collection to join>,
       localField: <field from the input documents>,
       foreignField: <field from the documents of the "from" collection>,
       let: { <var_1>: <expression>, …, <var_n>: <expression> },
       pipeline: [ <pipeline to run> ],
       as: <output array field>
     }
}
```

The `$lookup` accepts a document with these fields:

.. _lookup-single-equality:

### Equality Match with a Single Join Condition

To perform an equality match between a field from the input documents
with a field from the documents of the foreign collection, the
`$lookup` stage has this syntax:

```none
{
   $lookup:
     {
       from: <collection to join>,
       localField: <field from the input documents>,
       foreignField: <field from the documents of the "from" collection>,
       pipeline: [ <pipeline to run> ],
       as: <output array field>
     }
}
```

> **Note:** 

   In this example, ``pipeline`` is optional and runs after
   the local and foreign equality stage. 

The operation corresponds to this pseudo-SQL statement:

```sql
SELECT *, (
   SELECT ARRAY_AGG(*)
   FROM <collection to join>
   WHERE <foreignField> = <collection.localField>
) AS <output array field>
FROM collection;
```

> **Note:** 

   The SQL statements on this page are included for comparison to the
   MongoDB aggregation pipeline syntax. The SQL statements aren't
   runnable.

For MongoDB examples, see these pages:

- `lookup-single-equality-example`
- `unwind-example`
- `lookup-mergeObjects`

.. _lookup-syntax-let-pipeline:

### Join Conditions and Subqueries on a Foreign Collection

MongoDB supports:

- Executing a pipeline on a foreign collection.

- Multiple join conditions.

- Correlated and uncorrelated subqueries.

In MongoDB, an uncorrelated subquery means that every input document returns
the same result. A correlated subquery is a :ref:`pipeline 
<lookup-subquery-pipeline>` in a `$lookup` stage that uses the local
or ``input`` collection's fields to return results correlated to each incoming
document.

> **Note:** 

   .. include:: /includes/uncorrelated-subquery.rst

MongoDB correlated subqueries are comparable to SQL correlated
subqueries, where the inner query references outer query values. An
SQL uncorrelated subquery does not reference outer query values.

MongoDB 5.0 also supports :ref:`concise correlated subqueries
<lookup-syntax-concise-correlated-subquery>`.

To perform correlated and uncorrelated subqueries with two collections,
and perform other join conditions besides a single equality match, use
this `$lookup` syntax:

```javascript
{
   $lookup:
      {
         from: <foreign collection>,
         let: { <var_1>: <expression>, …, <var_n>: <expression> },
         pipeline: [ <pipeline to run on foreign collection> ],
         as: <output array field>
      }
}
```

The operation corresponds to this pseudo-SQL statement:

```sql
SELECT *, <output array field>
FROM collection
WHERE <output array field> IN (
   SELECT <documents as determined from the pipeline>
   FROM <collection to join>
   WHERE <pipeline>
);
```

See the following examples:

- `lookup-multiple-joins`
- `lookup-uncorrelated-subquery`

.. _lookup-syntax-concise-correlated-subquery:

### Correlated Subqueries Using Concise Syntax

.. versionadded:: 5.0

Starting in MongoDB 5.0, you can use a concise syntax for a correlated
subquery. Correlated subqueries reference document fields from a foreign
collection  *and* the "local" collection on which the
`~db.collection.aggregate()` method was run.

The following new concise syntax removes the requirement for an equality
match on the foreign and local fields inside an `$expr`
operator:

```javascript
{
   $lookup:
      {
         from: <foreign collection>,
         localField: <field from local collection's documents>,
         foreignField: <field from foreign collection's documents>,
         let: { <var_1>: <expression>, …, <var_n>: <expression> },
         pipeline: [ <pipeline to run> ],
         as: <output array field>
      }
}
```

The operation corresponds to this pseudo-SQL statement:

```sql
SELECT *, <output array field>
FROM localCollection
WHERE <output array field> IN (
   SELECT <documents as determined from the pipeline>
   FROM <foreignCollection>
   WHERE <foreignCollection.foreignField> = <localCollection.localField>
   AND <pipeline match condition>
);
```

See this example:

- `lookup-concise-correlated-subquery`

.. _lookup-behavior:

## Behavior

### Encrypted Collections

Starting in MongoDB 8.1, you can reference multiple encrypted collections in a
`$lookup` stage. However, ``$lookup`` does not support:

- Using an encrypted field as the join field in the ``localField`` or
  ``foreignField``.

  .. note::

     For drivers using {+csfle+}, you can use an encrypted field as a join
     field only if you are performing a self-join operation.

- Using any field in an encrypted array. An array is considered as encrypted if
  it contains any encrypted elements.

  - For example, you can't use any field within the resulting 
    `as` array of the ``$lookup`` operation, unless 
    you're using {+csfle+} and `$unwind` the ``as`` field.

### Views and Collation

### Restrictions

You cannot include the `$out` or the `$merge`
stage in the `$lookup` stage. That is, when specifying a
:ref:`pipeline for the foreign collection
<lookup-syntax-let-pipeline>`, you cannot include either stage in
the ``pipeline`` field.

```javascript
{
   $lookup:
   {
      from: <collection to join>,
      let: { <var_1>: <expression>, …, <var_n>: <expression> },
      pipeline: [ <pipeline to execute on the foreign collection> ],  // Cannot include $out or $merge
      as: <output array field>
   }
}
```

.. _fts-lookup-behavior:

### {+fts+} Support

Starting in MongoDB 6.0, you can specify the :atlas:`{+fts+}
</atlas-search>` `$search` or `$searchMeta` stage
in the ``$lookup`` pipeline to search collections on the Atlas
cluster. The `$search` or the `$searchMeta` stage
must be the first stage inside the ``$lookup`` pipeline.

For example, when you `lookup-syntax-let-pipeline` or run
`lookup-syntax-concise-correlated-subquery`, you can specify
`$search` or `$searchMeta` inside the pipeline as
shown below:

To see an example of `$lookup` with `$search`,
see the {+fts+} tutorial :atlas:`Run a {+fts+} $search Query
Using $lookup </atlas-search/tutorial/lookup-with-search/>`.

.. _lookup-sharded-collections:

### Sharded Collections

Starting in MongoDB 5.1, you can specify :ref:`sharded collections
<sharding-sharded-cluster>` in the ``from`` parameter of
`$lookup` stages.

Starting in MongoDB 8.0, you can use the ``$lookup`` stage within a
transaction while targeting a sharded collection.

### |sbe-title|

Starting in version 6.0, MongoDB can use the :ref:`slot-based execution
query engine <sbe-landing>` to execute `$lookup` stages
if *all* preceding stages in the pipeline can also be executed by the
|sbe-short| and none of the following conditions are true:

- The ``$lookup`` operation executes a pipeline on a foreign collection.
  To see an example of this kind of operation, see
  `lookup-syntax-let-pipeline`.

- The ``$lookup``'s ``localField`` or ``foreignField`` specify numeric
  components. For example: ``{ localField: "restaurant.0.review" }``.

- The ``from`` field of any ``$lookup`` in the pipeline specifies a view
  or sharded collection.

For more information, see `agg-lookup-optimization-sbe`.

.. _lookup-performance-considerations:

### Performance Considerations

``$lookup`` performance depends on the type of operation performed.
Refer to the following table for performance considerations for
different ``$lookup`` operations.

For general performance strategies, see :ref:`Indexing Strategies
<manual-indexing-strategies>` and :ref:`Query Optimization
<read-operations-indexing>`.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      .. _lookup-single-equality-example:

      Perform a Single Equality Join with ``$lookup``

      The following aggregation operation first filters the
      ``movies`` collection to movies with a ``runtime`` greater
      than ``1000``, then joins with the ``comments`` collection
      on the ``_id`` and ``movie_id`` fields:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/equality-join.snippet.equality-join.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/equality-join-output.sh
            :language: javascript

      The operation corresponds to this pseudo-SQL statement:

      .. code-block:: sql
         :copyable: false

         SELECT *, movie_comments
         FROM movies
         WHERE movie_comments IN (
            SELECT *
            FROM comments
            WHERE movie_id = movies._id
         );

      For more information, see
      `Equality Match Performance Considerations`.

      .. _unwind-example:

      Use ``$lookup`` with an Array

      If the ``localField`` is an array, you can match the array
      elements against a scalar ``foreignField`` without an
      `$unwind` stage.

      The following aggregation operation joins the ``movies``
      collection with the ``users`` collection, matching the
      ``cast`` array field from ``movies`` against the scalar
      ``name`` field from ``users``:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/array-lookup.snippet.array-lookup.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/array-lookup-output.sh
            :language: javascript

      .. _lookup-mergeObjects:

      Use ``$lookup`` with ``$mergeObjects``

      The `$mergeObjects` operator combines multiple
      documents into a single document.

      The following operation uses `$lookup` to join
      the ``movies`` collection with the ``comments`` collection,
      then uses `$mergeObjects` in
      `$replaceRoot` to merge the first comment document
      with the movie document:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/merge-objects.snippet.merge-objects.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/merge-objects-output.sh
            :language: javascript

      .. _lookup-multiple-joins:

      Use Multiple Join Conditions and a Correlated Subquery

      Pipelines can execute on a foreign collection and include
      multiple join conditions. The `$expr` operator enables
      more complex join conditions including conjunctions and
      non-equality matches.

      A join condition can reference a field in the local collection
      on which the `~db.collection.aggregate()` method was
      run and reference a field in the foreign collection. This
      allows a correlated subquery between the two collections.

      MongoDB 5.0 supports :ref:`concise correlated subqueries
      <lookup-concise-correlated-subquery>`.

      The following example:

      - Joins the ``movies`` and ``comments`` collections using the
        ``_id`` and ``movie_id`` fields.

      - Filters comments to include only those posted after the
        movie's release year.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/multiple-join-conditions.snippet.multiple-join-conditions.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/multiple-join-conditions-output.sh
            :language: javascript

      The operation corresponds to this pseudo-SQL statement:

      .. code-block:: sql
         :copyable: false

         SELECT *, post_release_comments
         FROM movies
         WHERE post_release_comments IN (
            SELECT name, date
            FROM comments
            WHERE movie_id = movies._id
            AND YEAR(date) > movies.year
         );

      .. include:: /includes/expr-operators-and-indexes.rst

      For example, if the index ``{ movie_id: 1 }`` exists on the
      ``comments`` collection:

      - The equality match on the ``comments.movie_id`` field uses
        the index.

      .. seealso::

         - `$expr`
         - `/reference/aggregation-variables/`

      .. _lookup-uncorrelated-subquery:

      Perform an Uncorrelated Subquery with ``$lookup``

      An aggregation pipeline `$lookup` stage can execute
      a pipeline on the foreign collection, which allows uncorrelated
      subqueries. An uncorrelated subquery does not reference the
      local document fields.

      .. note::

         .. include:: /includes/uncorrelated-subquery.rst

      The following operation joins the ``users`` collection with
      movies that have a runtime greater than 1000 minutes from the
      ``movies`` collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/uncorrelated-subquery.snippet.uncorrelated-subquery.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/uncorrelated-subquery-output.sh
            :language: javascript

      The operation corresponds to this pseudo-SQL statement:

      .. code-block:: sql
         :copyable: false

         SELECT *, long_movies
         FROM users
         WHERE long_movies IN (
            SELECT title, year
            FROM movies
            WHERE runtime > 1000
         );

      For more information, see
      `Uncorrelated Subquery Performance Considerations`.

      .. _lookup-concise-correlated-subquery:

      Perform a Concise Correlated Subquery with ``$lookup``

      .. versionadded:: 5.0

      Starting in MongoDB 5.0, an aggregation pipeline
      `$lookup` stage supports a :ref:`concise correlated
      subquery syntax <lookup-syntax-concise-correlated-subquery>`
      that improves joins between collections. The new concise syntax
      removes the requirement for an equality match on the foreign and
      local fields inside of an `$expr` operator in a
      `$match` stage.

      The following example:

      - Joins the ``movies`` and ``comments`` collections by matching
        the `localField` ``_id``
        with the `foreignField`
        ``movie_id``. The match is performed before the ``pipeline``
        is run.

      - Filters comments to include only those posted after the
        movie's release year, accessed using ``$$movie_year`` and
        ``$date`` respectively.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/concise-correlated-subquery.snippet.concise-correlated-subquery.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/concise-correlated-subquery-output.sh
            :language: javascript

      This example uses the older verbose syntax from MongoDB versions
      before 5.0 and returns the same results as the previous concise
      example:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/verbose-correlated-subquery.snippet.verbose-correlated-subquery.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/lookup/verbose-correlated-subquery-output.sh
            :language: javascript

      The previous examples correspond to this pseudo-SQL statement:

      .. code-block:: sql
         :copyable: false

         SELECT *, post_release_comments
         FROM movies
         WHERE post_release_comments IN (
            SELECT *
            FROM comments
            WHERE comments.movie_id = movies._id
            AND YEAR(comments.date) > movies.year
         );

      For more information, see
      `Correlated Subquery Performance Considerations`.

      .. _lookup-example-namespaces-in-subpipelines:

      Namespaces in Subpipelines

      .. include:: /includes/subpipeline-namespaces.rst

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      The following ``Comment`` class models the documents in the
      ``sample_mflix.comments`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Lookup.snippet.comment-class.cs
         :language: csharp

      The following ``LookupResult`` class stores the output of the
      ``$lookup`` stage:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Lookup.snippet.lookup-result-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$lookup``

         .. replacement:: method-name-and-link

            `Lookup() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Lookup.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            performs a left outer join between the ``movies`` and ``comments``
            collections. The code joins the ``Id`` field from each ``Movie``
            document to the ``MovieId`` field in the ``Comment`` documents.
            The comments for each movie are stored in a field named
            ``Comments`` in each ``LookupResult`` document.

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/Lookup.snippet.lookup.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/LookupOutput.txt
            :language: json
            :visible: false

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$lookup``

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            performs a left outer join between the ``movies`` and ``comments``
            collections. The code joins the ``_id`` field from each ``movie``
            document to the ``movie_id`` field in the ``comment`` documents. The
            ``comments`` field stores the comments for each movie in each
            ``movie`` document

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start lookup
         :end-before: //end lookup
         :language: javascript
         :dedent: 2
