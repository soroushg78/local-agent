==============================

# $or (query predicate operator)

   

.. query:: $or

   `$or` performs a logical ``OR`` operation on an array of one
   or more expressions and selects documents that satisfy at least one
   of the expressions.
   

## Compatibility

.. |operator-method| replace:: ``$or``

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

The `$or` operator has the following syntax:

```javascript
{ $or: [ { <expression1> }, { <expression2> }, ... , { <expressionN> } ] }
```

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

Consider the following example:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/or/or-movies.snippet.or-movies.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/or/or-movies-output.sh
   :language: javascript
```

This query selects all documents in the ``movies`` collection
that meet either of the following conditions:

- The ``runtime`` field value is greater than ``1000``.
- The ``year`` field value is earlier than ``1910``.

## Behaviors

.. _or-clauses-index:

### ``$or`` Clauses and Indexes

When evaluating the clauses in the `$or` expression, MongoDB
performs a collection scan or an index scan. If all clauses are
supported by indexes, MongoDB performs index scans. To use
indexes to evaluate an `$or` expression, all the clauses in the
`$or` expression must be supported by indexes. Otherwise,
MongoDB performs a collection scan.

When using indexes with `$or` queries, each clause of an
`$or` can use its own index. Consider this query:

code-examples/tested/command-line/mongosh/operators/or/or-index-query.snippet.or-index-query.js
   :language: javascript

To support this query, create one index on ``runtime`` and
another index on ``year``, rather than a compound index:

code-examples/tested/command-line/mongosh/operators/or/or-index-create.snippet.or-index-create.js
   :language: javascript

.. _or-and-text-queries:

### ``$or`` and ``text`` Queries

If `$or` includes a `$text` query, all clauses in the
`$or` array must be supported by an index. This is because a
``$text`` query *must* use an index, and `$or` can only use
indexes if all its clauses are supported by indexes. If the
``$text`` query cannot use an index, the query returns an
error.

> **Note:** 

   .. include:: /includes/text-search-legacy-atlas-section-main.rst

### ``$or`` and Geospatial Queries

``$or`` supports `geospatial clauses`.
However, if you use a near clause (`$near` or
`$nearSphere`), ``$or`` cannot contain any other clauses. Using
``$or`` with a single clause has the same effect as omitting the ``$or``
operator.

The following query is valid because ``$or`` uses a non-near
geospatial clause (``$geoIntersects``):

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/or/or-theaters-geointersects.snippet.or-theaters-geointersects.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/or/or-theaters-geointersects-output.sh
   :language: javascript
```

### ``$or`` and Sort Operations

When executing `$or` queries with a `~cursor.sort()`,
MongoDB can use indexes that support the `$or` clauses.

### ``$or`` and Partial Indexes

You can create `partial indexes` with `$or`. 
Use the ``partialFilterExpression`` of the `db.collection.createIndex()`
method to create a partial index. 

### ``$or`` Compared to ``$in``

If you use `$or` with ``<expressions>`` that are equality checks
for the value of the same field, use `$in` instead of
`$or`.

This query selects documents in the ``movies`` collection where
``year`` is ``1903`` or ``1909``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/or/or-equivalent-in.snippet.or-equivalent-in.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/or/or-equivalent-in-output.sh
   :language: javascript
```

### Nested ``$or`` Clauses

You can nest `$or` operations.

.. seealso::

   - `$and`
   - `~db.collection.find()`
   - `~cursor.sort()`
   - `$in`

### Error Handling

.. |and-or| replace:: ``$or``
.. |true-false| replace:: ``true``

To allow the query engine to optimize queries, |and-or| handles
errors as follows:

- If any expression supplied to |and-or| would cause an error when
  evaluated alone, the |and-or| containing the expression may cause an
  error but an error is not guaranteed.

- An expression supplied after the first expression supplied to |and-or|
  may cause an error even if the first expression evaluates to
  |true-false|.
