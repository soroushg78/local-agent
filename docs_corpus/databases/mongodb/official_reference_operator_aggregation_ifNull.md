=============================

# $ifNull (expression operator)

## Definition

.. expression:: $ifNull

The `$ifNull` expression evaluates input expressions for
null values and returns:
   
- The first non-null input `expression`
  value found.
   
- A replacement `expression` value if all
  input expressions evaluate to null.
     
`$ifNull` treats undefined values and missing fields as
null.
   

## Compatibility

.. |operator-method| replace:: ``$ifNull``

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

```none
{
   $ifNull: [
      <input-expression-1>,
      ...
      <input-expression-n>,
      <replacement-expression-if-null>
   ]
}
```

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Single Input Expression

The following example uses `$ifNull` to return:

- ``rated`` if the ``rated`` field is non-null.

- ``"Not Rated"`` string if ``rated`` is null or missing.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/ifNull/single-input.snippet.if-null-single-input.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/ifNull/single-input-output.sh
   :language: javascript
```

### Multiple Input Expressions

.. versionadded:: 5.0

The following example uses `$ifNull` to return:

- ``tomatoes.critic.rating`` if it's non-null.

- ``tomatoes.viewer.rating`` if ``tomatoes.critic.rating`` is null
  or missing and ``tomatoes.viewer.rating`` is non-null.

- ``0`` if both ``tomatoes.critic.rating`` and
  ``tomatoes.viewer.rating`` are null or missing.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/ifNull/multiple-input.snippet.if-null-multiple-input.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/ifNull/multiple-input-output.sh
   :language: javascript
```
