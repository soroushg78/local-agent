.. _median-aggregation:

# $median (accumulator operator)

  :local:
  :backlinks: none
  :depth: 1
  :class: singlecol

.. Substitution used in includes and in the body of this text
.. |operatorName| replace:: ``$median``

## Definition

.. group:: $median

   .. versionadded:: 7.0

   .. include:: /includes/aggregation/fact-return-median-accumulator.rst

The ``$median`` accumulator is available in these stages:

- `$bucket`
- `$bucketAuto`
- `$group`

> **Note:** Other Uses of ``$median``

   This page describes ``$median`` when used as an **accumulator**.
   Accumulators return an aggregated value across a group of input
   documents.

   You can also use ``$median`` in these other contexts:

   - `$median (expression)`, which returns
     the median of an array of values within a single document.
   - :window:`$median (window function) <$median>`, which is used in
     the `$setWindowFields` stage to return the median
     value from documents in a window.

## Syntax

```javascript
{
   $median: {
      input: <number>,
      method: <string>
   }
}
```

### Command Fields

|operatorName| takes the following fields:

## Behavior

When used as an accumulator, ``$median``:

- Calculates a single result for all the documents in the group.
- Uses the `t-digest <https://arxiv.org/abs/1902.04023>`__ algorithm for
  calculation of approximate percentiles. Approximation is necessary to
  calculate the median using a data structure of bounded size.

### Calculation Considerations

When used as an accumulator, ``$median`` always uses an approximation
algorithm. As a result, the computed percentiles ``$median`` returns on
the same data set might differ on each run, due to pseudorandomness in
the t-digest approximation algorithm. Additionally, ``$median`` may
return a value that differs slightly from the true statistical median.

## Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The following example uses ``$median`` to calculate the median IMDb
rating of Action movies per year from 2000 to 2004:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/median/median-rating-by-year.js
   :language: shell
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/median/median-rating-by-year-output.sh
   :visible: false
   :language: shell
```

In the preceding pipeline:

- `$match` filters for Action movies released between 2000
  and 2004 with a valid IMDb rating.
- `$group` groups documents by ``year`` and uses ``$median``
  to calculate the median ``imdb.rating`` across all Action movies in
  each year.
- `$sort` sorts the results by year in ascending order.

## Learn More

- `$median (expression)`
- :window:`$median (window function) <$median>`
- :group:`$percentile`
