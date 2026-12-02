===================================

# $dateToString (expression operator)

## Definition

.. expression:: $dateToString

   Converts a date object to a string according to a user-specified
   format.

   The ``$dateToString`` expression has the following
   `operator expression syntax`:

.. |operator-method| replace:: ``$dateToString``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

   The ``$dateToString`` expression takes a document with the following fields:

The `$dateToString` expression has the following
`operator expression syntax`:

```javascript
{ $dateToString: {
    date: <dateExpression>,
    format: <formatString>,
    timezone: <tzExpression>,
    onNull: <expression>
} }
```

.. seealso::

   - `$toString`
   - `$convert`

.. _format-specifiers:

## Format Specifiers

## Example

The following example uses the ``movies`` collection from the :ref:`sample_mflix
sample dataset <sample-mflix>`.  For details on how to load this dataset into
your deployment, see `Load the sample dataset`.

The following aggregation uses ``$dateToString`` to
return the ``date`` field from the ``comments`` collection as formatted
strings. The ``$match`` stage matches one document:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/dateToString/convert-date-to-string.snippet.convert-date-to-string.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/dateToString/convert-date-to-string-output.sh
   :language: javascript
```
