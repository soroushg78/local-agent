===============================

# $nin (query predicate operator)

.. query:: $nin

   `$nin` selects documents where:

   - the specified field value is not in the specified array **or**
   - the specified field does not exist.

## Compatibility

.. |operator-method| replace:: ``$nin``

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

The `$nin` operator has the following form:

```javascript
{ field: { $nin: [ <value1>, <value2> ... <valueN> ] } }
```

## Behavior

### Type Bracketing

Unlike the inequality operators (`$gt`, `$gte`,
`$lt`, and `$lte`), ``$nin`` doesn't use type bracketing.
Instead, it matches documents where the field value is not one of the
specified values, regardless of the value's type.

For example, ``{ a: { $nin: [ 2, 4 ] } }`` also matches documents where
``a`` is a string.

### Match an Array Value

If ``field`` has an array, the `$nin` operator selects
the documents whose ``field`` has an array with **no** element equal to
a value in the specified array. For example, ``<value1>``,
``<value2>``, and so on.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Select on Unmatching Documents

The following example returns movies where ``runtime`` is greater
than ``1000`` minutes and ``rated`` is not in ``[ "G", "PG" ]``.
Because ``$nin`` also matches documents that don't contain the
``rated`` field, the query returns movies even when the rating data
is unavailable:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/query/operators/nin/nin-find.snippet.nin-find.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/query/operators/nin/nin-find-output.sh
   :language: javascript
   :visible: false
```

### Select on Elements Not in an Array

The following example sets the ``exclude`` field to ``true`` for
movies that don't have ``"Drama"`` in their ``genres`` array:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/query/operators/nin/nin-update.snippet.nin-update.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/query/operators/nin/nin-update-output.sh
   :language: javascript
   :visible: false
```

`~db.collection.updateMany()` also selects a document when the
document does not contain the field `$nin` is matching on.

## Learn More

- `~db.collection.find()`
- `~db.collection.updateMany()`
- `$set`
