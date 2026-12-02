===============================

# $not (query predicate operator)

## Definition

.. query:: $not

   `$not` performs a logical ``NOT`` operation on the
   specified ``<operator-expression>`` and selects the documents that
   do *not* match the ``<operator-expression>``. This includes
   documents that do not contain the ``field``.

## Compatibility

.. |operator-method| replace:: ``$not``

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

The `$not` operator has the following form:

```javascript
{ field: { $not: { <operator-expression> } } }
```

Consider the following example:

```javascript
db.movies.find( { runtime: { $not: { $gt: 180 } } } )
```

The example selects all documents in the ``movies`` collection where:

- the ``runtime`` field value is less than or equal to ``180`` **or**
- the ``runtime`` field does not exist

``{ $not: { $gt: 180 } }`` differs from the `$lte`
operator. ``{ $lte: 180 }`` returns *only* the documents where the
``runtime`` field exists and its value is less than or equal to
``180``.

Use the ``$not`` operator with another operator expression. To use
``$not`` for an inequality check, use:

```javascript
{ runtime: { $not: { $eq: 120 } } }
```

The preceding query is equivalent to:

```javascript
{ runtime: { $ne: 120 } }
```

The following query is invalid because it compares a field without an
operator:

```javascript
{ runtime: { $not: 120 } }
```

## Behavior

### Arrays

The ``$not`` operator can yield unexpected results when used with an
array. To match documents based on multiple false conditions, use
`$nor`.

### Regular Expressions

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

`$not` supports logical ``NOT`` operations on:

- Regular expression objects, such as ``/pattern/``.

  The following example returns movies where ``runtime`` is greater
  than ``1000`` minutes and ``title`` does not start with the letter
  ``T``. Because ``$not`` also matches documents that don't contain
  the ``title`` field, the query returns movies even when title data
  is unavailable:

  .. io-code-block::
     :copyable: true

     .. input:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex.snippet.not-regex.js
        :language: javascript
        :category: usage example

     .. output:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex-output.sh
        :language: javascript
        :visible: false

- `$regex` operator expressions.

  The following two queries return movies where ``runtime`` is
  greater than ``1000`` minutes and ``title`` does not start with
  the letter ``T``. The first query passes a string to ``$regex``:

  .. io-code-block::
     :copyable: true

     .. input:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex-string.snippet.not-regex-string.js
        :language: javascript
        :category: usage example

     .. output:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex-string-output.sh
        :language: javascript
        :visible: false

  The second query passes a regex literal to ``$regex``:

  .. io-code-block::
     :copyable: true

     .. input:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex-literal.snippet.not-regex-literal.js
        :language: javascript
        :category: usage example

     .. output:: /code-examples/tested/command-line/mongosh/query/operators/not/not-regex-literal-output.sh
        :language: javascript
        :visible: false

- Driver language regular expression objects.

  For example, the following `PyMongo
  <https://pymongo.readthedocs.io/en/stable/index.html>`__ query uses
  Python's ``re.compile()`` method to compile a regular expression:

  .. code-block:: python

     import re
     for noMatch in db.inventory.find( { "item": { "$not": re.compile("^p.*") } } ):
         print noMatch

## Learn More

- `~db.collection.find()`
- `$set`
- `$gt`
- `$regex`
- `$eq`
