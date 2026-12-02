=============================

# $concat (expression operator)

## Definition

.. expression:: $concat

   Concatenates strings and returns the concatenated string.

   ``$concat`` has this syntax:

   .. code-block:: javascript

        { $concat: [ <expression1>, <expression2>, ... ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>` as long as they resolve to
   strings. For more information on expressions, see
   `aggregation-expressions`.

   If the argument resolves to a value of ``null`` or refers to a field
   that is missing, ``$concat`` returns ``null``.

## Example

The following example uses the ``movies`` collection from the :ref:`sample_mflix
sample dataset <sample-mflix>`.  For details on how to load this dataset into
your deployment, see `Load the sample dataset`.

Use the ``$concat`` operator to concatenate the ``title`` field and
the ``rated`` field with a " - " delimiter. The ``runtime`` filter
limits the result to a small, representative set of documents:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/concat/concat-title-rated.snippet.concat-title-rated.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/concat/concat-title-rated-output.sh
   :language: javascript
```
