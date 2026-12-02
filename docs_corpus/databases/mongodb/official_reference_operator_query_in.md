==============================

# $in (query predicate operator)

.. query:: $in

   The ``$in`` operator selects the documents where the value
   of a field equals any value in the specified array.

## Compatibility

.. |operator-method| replace:: ``$in``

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

The ``$in`` operator has the following form:

```javascript
{ field: { $in: [ <value1>, <value2>, ... <valueN> ] } }
```

> **Note:** 

   This document describes the ``$in`` query operator.
   For the ``$in`` aggregation operator, see
   `/reference/operator/aggregation/in`.

## Behavior

### Match an Array Value

If ``field`` has an array, the ``$in`` operator
selects the documents whose ``field`` has an array that contains
at least one element that matches a value in the specified array.
For example, ``<value1>``, ``<value2>``, and so on.

### Performance

``$in`` compares each parameter to each document in the
collection, which can cause performance issues. To improve
performance, create an index on the ``field`` you want to
query. An index allows MongoDB to create bounds for each
``$in`` element and search more efficiently.

## Query Data on Atlas by Using {+fts+}

.. |search-operator| replace:: `in-ref` 
.. |manual-operator| replace:: ``$in``

For data stored in :atlas:`{+atlas+} </>`, you can use the 
:atlas:`{+fts+} </atlas-search>` |search-operator| 
operator when running `$search` queries. Running 
|manual-operator| after `$search` is less performant 
than running `$search` with the |search-operator|
operator.

To learn more about the {+fts+} version of this operator, 
see the |search-operator| operator in the Atlas documentation.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Match Values

This query selects documents in the ``movies`` collection where the
value of the ``rated`` field is ``"G"`` or ``"TV-G"``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/in/in-find/in-find.snippet.in-find.js  
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/operators/in/in-find/output.sh
```

Although you can write the query using the `$or` operator,
use the ``$in`` operator rather than the `$or` operator
when performing equality checks on the same field.

### Match Values in an Array

The following `~db.collection.updateMany()` operation sets the
``familyFriendly`` field to ``true`` when the ``rated`` array has at least one
element that matches either ``"G"`` or ``"TV-G"``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/in/in-update/in-update.snippet.in-update.js   
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/in/in-update/output.sh
```

For additional examples on querying arrays, see:

- :ref:`<read-operations-arrays>`
- :ref:`<array-match-embedded-documents>`

For additional examples on querying, see 
:ref:`<read-operations-query-document>`.

.. _query-in-regex:

### Use ``$in`` with a Regular Expression

The ``$in`` operator can select documents using regular expressions
of the form ``/pattern/``. 

This query selects documents in the ``movies`` collection where the
``plot`` field either starts with ``Alien`` or contains ``sci-fi``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/in/in-regex/in-regex.snippet.in-regex.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/in/in-regex/output.sh
```

## Learn More

- `~db.collection.find()`
- `~db.collection.updateMany()`
- `$or`
- `$set`
- `$elemMatch`
