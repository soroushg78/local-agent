=========================

# $in (expression operator)

## Definition

.. expression:: $in

   Returns a boolean indicating whether a specified value is in an
   array.

   .. note::

      This document describes the `$in` aggregation
      operator. For the ``$in`` query operator, see
      `/reference/operator/query/in`.

   `$in` has the following :ref:`operator expression syntax
   <agg-quick-ref-operator-expressions>`:

   .. code-block:: javascript

      { $in: [ <expression>, <array expression> ] }

   .. list-table::
      :header-rows: 1
      :widths: 40 60

      * - Operand
        - Description

      * - ``<expression>`` 

        - Any valid expression :ref:`expression
          <aggregation-expressions>`.

      * - ``<array expression>`` 

        - Any valid `expression` that
          resolves to an array.

   Unlike the `$in` query operator, the aggregation
   `$in` operator does not support matching by
   `regular expressions`.

   .. list-table::
      :header-rows: 1
      :widths: 95 5

      * - Example
        - Results

      * - ``{ $in: [ 2, [ 1, 2, 3 ] ] }``
        - ``true``

      * - ``{ $in: [ "abc", [ "xyz", "abc" ] ] }``
        - ``true``

      * - ``{ $in: [ "xy", [ "xyz", "abc" ] ] }``
        - ``false``

      * - ``{ $in: [ [ "a" ], [ "a" ] ] }``
        - ``false``

      * - ``{ $in: [ [ "a" ], [ [ "a" ] ] ] }``
        - ``true``

      * - ``{ $in: [ /^a/, [ "a" ] ] }``
        - ``false``

      * - ``{ $in: [ /^a/, [ /^a/ ] ] }``
        - ``true``

## Behavior

`$in` fails with an error in either of the
following cases: if the $in expression is not given exactly two
arguments, or if the second argument does not resolve to an array.

## Example

The following example uses the ``movies`` collection from the :ref:`sample_mflix
sample dataset <sample-mflix>`.  For details on how to load this dataset into
your deployment, see `Load the sample dataset`.

This aggregation operation looks at the ``genres`` array in
each movie and determines whether the string ``"Drama"`` is present:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/in/in-genre.snippet.in-genre.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/in/in-genre-output.sh
   :language: javascript
```
