==============================

# $gt (query predicate operator)

## Definition

.. query:: $gt

   ``$gt`` selects documents where the value of the field is
   greater than (``>``) the specified value.

## Compatibility

.. |operator-method| replace:: ``$gt``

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

The ``$gt`` operator has this form:

```javascript
{ field: { $gt: value } }
```

## Behavior

Inequality comparison operators use :ref:`type bracketing
<type-bracketing>`: a comparison on a given BSON type filters out
values of a different type.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Match Document Fields

This example selects documents in the ``movies`` collection where
``runtime`` is greater than ``1000`` minutes:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/gt/gt-find/gt-find.snippet.gt-find.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/gt/gt-find/output.sh
```

### Perform an Update Based on Embedded Document Fields

This `~db.collection.updateMany()` operation matches an embedded
document named ``imdb``, with a subfield named ``rating``. The operation
sets ``{ highestRated: true }`` in documents where ``rating`` is greater
than ``9.5``.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/gt/gt-update/gt-update.snippet.gt-update.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/gt/gt-update/output.sh
```

## Learn More

- `~db.collection.find()`
- `$set`
- `~db.collection.updateMany()`
