================================

# $expr (query predicate operator)

## Definition

.. versionchanged:: 5.0

.. query:: $expr

   Allows the use of `expressions` within
   a :term:`query predicate`.

## Compatibility

.. |operator-method| replace:: ``$expr``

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
{ $expr: { <expression> } }
```

The argument can be any valid expression.

## Behavior

### $expr in $lookup Operations

When ``$expr`` appears in a `$match` stage that is part of a
`$lookup` subpipeline, ``$expr`` can refer to ``let``
variables defined by the ``$lookup`` stage. For an example, see
`lookup-multiple-joins`.

The `$eq`, `$lt`, `$lte`,
`$gt`, and `$gte` comparison operators placed in
an `$expr` operator can use an index on the ``from`` collection
referenced in a `$lookup` stage. Limitations:

- Indexes can only be used for comparisons between fields and constants, so the
  ``let`` operand must resolve to a constant.
  
  For example, a comparison between ``$a`` and a constant 
  value can use an index, but a comparison between ``$a`` and ``$b`` 
  cannot.

- Indexes are not used for comparisons where the ``let`` operand resolves to an
  empty or missing value.

- `Multikey`, `partial`, or 
  `sparse` indexes are not used.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. _expr-reference-single-document-example:

### Compare Two Fields from a Single Document

``$expr`` can contain expressions that compare fields from the same
document.

The following operation uses `$expr` to find documents in the
``movies`` collection where the Rotten Tomatoes viewer rating exceeds
the critic rating:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/expr/find.snippet.expr-find-viewer-gt-critic.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/expr/find-output.js
   :language: javascript
```

### Use $expr With Conditional Statements

Some queries need to execute conditional logic when 
defining a query filter. The aggregation pipeline provides the
`$cond` operator to express conditional statements. By using
``$expr`` with the `$cond` operator, you can
specify a conditional filter for your query statement.

Assume you want to calculate a weighted score for movies so that
highly-rated movies with few votes do not dominate the results:

- If ``imdb.votes`` is greater than or equal to 1000, the weighted
  score is the full ``imdb.rating``.

- If ``imdb.votes`` is less than 1000, the weighted score is 0.5 of
  the ``imdb.rating``.

You would like to know which movies in the ``movies`` collection have a
weighted score greater than ``9``.

The following example uses ``$expr`` with `$cond` to
calculate the weighted score based on ``imdb.votes`` and 
`$gt` to return documents whose calculated weighted score
is greater than ``9``:

code-examples/tested/command-line/mongosh/aggregation/expressions/expr/weighted-score.snippet.expr-weighted-score.js
   :language: javascript
   :category: usage example

The following table shows the weighted score for selected documents and
whether the weighted score is greater than ``9`` (i.e. whether the
document meets the query condition).

 :header-rows: 1
 :widths: 60 10 30

 * - Document
   - Weighted Score
   - > 9
 * - ``{ title: "The Shawshank Redemption", imdb: { rating: 9.3, votes: 1521105 } }``
   - 9.3
   - ``true``
 * - ``{ title: "The Godfather", imdb: { rating: 9.2, votes: 1038358 } }``
   - 9.2
   - ``true``
 * - ``{ title: "Fight Club", imdb: { rating: 8.9, votes: 1191784 } }``
   - 8.9
   - ``false``
 * - ``{ title: "Planet Earth", imdb: { rating: 9.5, votes: 82896 } }``
   - 9.5
   - ``true``
 * - ``{ title: "Hollywood", imdb: { rating: 9.1, votes: 511 } }``
   - 4.55
   - ``false``

The `db.collection.find()` operation returns 5 documents whose
calculated weighted score is greater than ``9``:

code-examples/tested/command-line/mongosh/aggregation/expressions/expr/weighted-score-output.sh
   :language: javascript
   :category: example return object

Even though `$cond` calculates a weighted score, that score
is not reflected in the returned documents. Instead, the returned
documents represent the matching documents in their original state.
