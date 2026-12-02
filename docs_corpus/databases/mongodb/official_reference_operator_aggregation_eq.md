=========================

# $eq (expression operator)

## Definition

.. expression:: $eq

   Compares two values and returns:

   - ``true`` when the values are equivalent.

   - ``false`` when the values are not equivalent.

   .. include:: /includes/extracts/fact-agg-comparison-expression-eq.rst

   ``$eq`` has this syntax:

   .. code-block:: javascript

      { $eq: [ <expression1>, <expression2> ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>`. For more information on expressions, see
   `aggregation-expressions`.

## Example

The following example uses the ``movies`` collection from the :ref:`sample_mflix
sample dataset <sample-mflix>`.  For details on how to load this dataset into
your deployment, see `Load the sample dataset`.

This aggregation operation uses the `$eq` operator
to determine if the ``year`` field equals ``1978``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/eq/eq-year.snippet.eq-year.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/eq/eq-year-output.sh
   :language: javascript
```
