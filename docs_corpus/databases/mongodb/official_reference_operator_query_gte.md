===============================

# $gte (query predicate operator)

   

   

## Definition

.. query:: $gte

   ``$gte`` selects documents where the value of the specified
   field is greater than or equal (``>=``) to the specified value.

## Compatibility

.. |operator-method| replace:: ``$gte``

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

The ``$gte`` operator has the following form:

```javascript
{ field: { $gte: value } }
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
``runtime`` is greater than or equal to ``720`` minutes:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/gte/gte-find/gte-find.snippet.gte-find.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/gte/gte-find/output.sh
```

### Perform an Update Based on Embedded Document Fields

This `~db.collection.updateMany()` operation matches an embedded
document named ``imdb``, with a subfield named ``rating``. It sets
``{ highestRated: true }`` in each document where ``rating`` is greater than
or equal to ``9.5``.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/gte/gte-update/gte-update.snippet.gte-update.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/gte/gte-update/output.sh
```

To set the ``higestRated`` field in only the first document where
``imdb.rating`` is greater than ``9.5``, use 
`~db.collection.updateOne()`.

## Learn More

- `~db.collection.find()`
- `~db.collection.updateMany()`
- `$set`
