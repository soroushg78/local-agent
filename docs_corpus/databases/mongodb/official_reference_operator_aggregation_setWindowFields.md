====================================

# $setWindowFields (aggregation stage)

## Definition

.. pipeline:: $setWindowFields

.. versionadded:: 5.0

Performs operations on a specified span of documents in a collection,
known as a *window*, and returns the results based on the chosen
`window operator`.

For example, you can use the `$setWindowFields` stage to
output the:

- Difference in sales between two documents in a collection.
  
- Sales rankings.

- Cumulative sales totals.

- Analysis of complex time series information without exporting the
  data to an external database.

.. _setWindowFields-syntax:

## Syntax

The `$setWindowFields` stage syntax:

```none
{
   $setWindowFields: {
      partitionBy: <expression>,
      sortBy: {
         <sort field 1>: <sort order>,
         <sort field 2>: <sort order>,
         ...,
         <sort field n>: <sort order>
      },
      output: {
         <output field 1>: {
            <window operator>: <window operator parameters>,
            window: {
               documents: [ <lower boundary>, <upper boundary> ],
               range: [ <lower boundary>, <upper boundary> ],
               unit: <time unit>
            }
         },
         <output field 2>: { ... },
         ...
         <output field n>: { ... }
      }
   }
}
```

The `$setWindowFields` stage takes a document with these
fields:

.. seealso::

   `setWindowFields-examples`

## Behavior

The `$setWindowFields` stage appends new fields to existing
documents. You can include one or more `$setWindowFields`
stages in an aggregation operation.

Starting in MongoDB 5.3, you can use the `$setWindowFields`
stage with `transactions` and the
:readconcern:`"snapshot"` read concern.

The ``$setWindowFields`` stage doesn't guarantee the order of the
returned documents. Although the stage sorts the documents within each
partition by `sortBy`, that ordering
affects only how the stage determines the windows, not the order of
the documents it returns. To guarantee a particular output order, use
a `$sort` stage.

.. _setWindowFields-window-operators:

## Window Operators

These operators can be used with the `$setWindowFields` stage:

.. _setWindowFields-accumulator-operators:

- Accumulator operators: :group:`$addToSet`, :group:`$avg`, 
  :group:`$bottom`, :group:`$bottomN`, :group:`$concatArrays`, 
  :group:`$count`, :group:`$covariancePop`, :group:`$covarianceSamp`, 
  :group:`$derivative`, :group:`$expMovingAvg`, :group:`$firstN`, 
  :group:`$integral`, :group:`$lastN`, :group:`$max`, :group:`$maxN`,
  :group:`$median`, :window:`$mergeObjects`, :group:`$min`, :group:`$minN`, 
  :group:`$percentile`, :group:`$push`, :group:`$setUnion`, :group:`$stdDevSamp`, 
  :group:`$stdDevPop`, :group:`$sum`, :group:`$top`, :group:`$topN`.

.. _setWindowFields-gap-filling-operators:

- Gap filling operators: :group:`$linearFill` and :group:`$locf`.

.. _setWindowFields-order-operators:

- Order operators: :group:`$first`, :group:`$last`, and :group:`$shift`.

.. _setWindowFields-rank-operators:

- Rank operators: :group:`$denseRank`, :group:`$documentNumber`, and
  :group:`$rank`.

- Range operator: :group:`$minMaxScaler`

## Explain Output

.. versionadded:: 8.3

If you run `explain` on a ``$setWindowsFields`` operation, the output
contains a ``peakTrackedMemBytes`` field that contains the maximum number of
bytes of tracked memory in use. For more information, see
:data:`explain.executionStats.peakTrackedMemBytes`. 

.. _setWindowFields-restrictions:

## Restrictions

Restrictions for the `$setWindowFields` stage:

- Before MongoDB 5.3, the `$setWindowFields`
  stage cannot be used:

  - Within `transactions`.
  - With :readconcern:`"snapshot"` read concern.

- `sortBy` is required for:

  - `Rank` and :ref:`order
    <setWindowFields-order-operators>` window operators.

  - Bounded windows (either a :ref:`documents
    <setWindowFields-documents>` window or a :ref:`range
    <setWindowFields-range>` window).

  - :group:`$linearFill` operator.

- `Range` windows require all :ref:`sortBy
  <setWindowFields-sortBy>` values to be numbers.

- `Time range` windows require all
  `sortBy` values to be dates.

- `Range` and :ref:`time range
  <setWindowFields-unit>` windows can only contain one :ref:`sortBy
  <setWindowFields-sortBy>` field and the sort must be ascending.

- You cannot specify both a `documents`
  window and a `range` window.

- These operators use an implicit window and return an error if you
  specify a `window` option:

  - `Rank` operators.

  - :group:`$shift` operator.

- For `range` windows, only numbers in
  the specified range are included in the window. Missing, undefined,
  and ``null`` values are excluded.

- For `time range` windows:

  - Only date and time types are included in the window.

  - Numeric boundary values must be integers. For example, you can use 2
    hours as a boundary but you cannot use 1.5 hours.

- For empty windows or windows with incompatible values (for example,
  using :group:`$sum` on strings), the returned value depends on the
  operator:

  - For :group:`$count` and :group:`$sum`, the returned value is ``0``.

  - For :group:`$addToSet` and :group:`$push`, the returned value is an
    empty array.

  - For all other operators, the returned value is ``null``.

.. _setWindowFields-examples:

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      .. _setWindowFields-documents-window-examples:

      Documents Window Examples

      Use Documents Window to Obtain Cumulative Runtime for Each Rating

      This example uses a `documents`
      window in `$setWindowFields` to output the cumulative
      ``runtime`` for each ``rated`` value. In the example output, the
      ``cumulativeRuntimeForRating`` field shows the cumulative
      ``runtime`` for each rating.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-runtime-for-rating.snippet.cumulative-runtime-for-rating.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-runtime-for-rating-output.sh
            :language: javascript

      In the example:

      .. include:: /includes/setWindowFields-partition-sort-rating.rst

      - ``output``:

        - Sets the ``cumulativeRuntimeForRating`` field to the
          cumulative ``runtime`` for each ``rated`` value, which
          increases by successive additions to the previous value in
          the partition.

        - Calculates the cumulative ``runtime`` using the :group:`$sum`
          operator run in a `documents`
          window.

          The `window` contains documents
          between an ``unbounded`` lower limit and the ``current``
          document. This means :group:`$sum` returns the cumulative
          ``runtime`` for the documents between the beginning of the
          partition and the current document.

      Use Documents Window to Obtain Cumulative Runtime for Each Year

      This example uses a `documents`
      window in `$setWindowFields` to output the cumulative
      ``runtime`` for each `$year` in ``released``. In the
      example output, the ``cumulativeRuntimeForYear`` field shows the
      cumulative ``runtime`` for each year.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-runtime-for-year.snippet.cumulative-runtime-for-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-runtime-for-year-output.sh
            :language: javascript

      In the example:

      - ``partitionBy: { $year: "$released" }`` :ref:`partitions
        <setWindowFields-partitionBy>` the documents in the collection
        by `$year` in ``released``. There are partitions
        for ``1993``, ``1994``, and ``1995``.

      - ``sortBy: { released: 1 }`` :ref:`sorts
        <setWindowFields-sortBy>` the documents in each partition by
        ``released`` in ascending order (``1``), so the earliest
        ``released`` date is first.

      - ``output``:

        - Sets the ``cumulativeRuntimeForYear`` field to the cumulative
          ``runtime`` for each year, which increases by successive
          additions to the previous value in the partition.

        - Calculates the cumulative ``runtime`` using the :group:`$sum`
          operator run in a `documents`
          window.

          The `window` contains documents
          between an ``unbounded`` lower limit and the ``current``
          document. This means :group:`$sum` returns the cumulative
          ``runtime`` for the documents between the beginning of the
          partition and the current document.

      Use Documents Window to Obtain Moving Average Runtime for Each Year

      This example uses a `documents`
      window in `$setWindowFields` to output the moving
      average ``runtime``. In the example output, the ``averageRuntime``
      field shows the moving average ``runtime``.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/moving-average-runtime-for-year.snippet.moving-average-runtime-for-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/moving-average-runtime-for-year-output.sh
            :language: javascript

      In the example:

      - ``partitionBy: { $year: "$released" }`` :ref:`partitions
        <setWindowFields-partitionBy>` the documents in the collection
        by `$year` in ``released``. There are partitions
        for ``1993``, ``1994``, and ``1995``.

      - ``sortBy: { released: 1 }`` :ref:`sorts
        <setWindowFields-sortBy>` the documents in each partition by
        ``released`` in ascending order (``1``), so the earliest
        ``released`` date is first.

      - ``output``:

        - Sets the ``averageRuntime`` field to the moving average
          ``runtime`` for each year.

        - Calculates the moving average ``runtime`` using the
          :group:`$avg` operator run in a :ref:`documents
          <setWindowFields-documents>` window.

          The `window` contains documents
          between ``-1`` and ``0``. This means :group:`$avg` returns the
          moving average ``runtime`` between the document before the
          current document (``-1``) and the current document (``0``) in
          the partition.

      Use Documents Window to Obtain Cumulative and Maximum Runtime for Each Year

      This example uses a `documents`
      window in `$setWindowFields` to output the cumulative
      and maximum ``runtime`` values for each `$year` in
      ``released``. In the example output, the
      ``cumulativeRuntimeForYear`` field shows the cumulative
      ``runtime`` and the ``maximumRuntimeForYear`` field shows the
      maximum ``runtime``.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-and-maximum-runtime-for-year.snippet.cumulative-and-maximum-runtime-for-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cumulative-and-maximum-runtime-for-year-output.sh
            :language: javascript

      In the example:

      - ``partitionBy: { $year: "$released" }`` :ref:`partitions
        <setWindowFields-partitionBy>` the documents in the collection
        by `$year` in ``released``. There are partitions
        for ``1993``, ``1994``, and ``1995``.

      - ``sortBy: { released: 1 }`` :ref:`sorts
        <setWindowFields-sortBy>` the documents in each partition by
        ``released`` in ascending order (``1``), so the earliest
        ``released`` date is first.

      - ``output``:

        - Sets the ``cumulativeRuntimeForYear`` field to the cumulative
          ``runtime`` for each year.

        - Calculates the cumulative ``runtime`` using the :group:`$sum`
          operator run in a `documents`
          window.

          The `window` contains documents
          between an ``unbounded`` lower limit and the ``current``
          document. This means :group:`$sum` returns the cumulative
          ``runtime`` for the documents between the beginning of the
          partition and the current document.

        - Sets the ``maximumRuntimeForYear`` field to the maximum
          ``runtime`` for each year.

        - Calculates the maximum ``runtime`` of all the documents using
          the :group:`$max` operator run in a :ref:`documents
          <setWindowFields-documents>` window.

          The `window` contains documents
          between an ``unbounded`` lower and ``upper`` limit. This means
          :group:`$max` returns the maximum ``runtime`` for the
          documents in the partition.

      .. _setWindowFields-range-window-example:

      Range Window Example

      This example uses a `range` window in
      `$setWindowFields` to return the sum of the ``runtime``
      values of movies released within plus or minus 10 minutes of the
      current document's ``runtime`` value. In the example output, the
      ``runtimeFromSimilarMovies`` field shows the sum of the
      ``runtime`` values for documents in the window.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/range-window-similar-runtime.snippet.range-window-similar-runtime.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/range-window-similar-runtime-output.sh
            :language: javascript

      In the example:

      - ``partitionBy: "$rated"`` :ref:`partitions
        <setWindowFields-partitionBy>` the documents in the collection
        by ``rated``. The partitions are ``G``, ``PG``, ``PG-13``, and
        ``R``.

      - ``sortBy: { runtime: 1 }`` :ref:`sorts
        <setWindowFields-sortBy>` the documents in each partition by
        ``runtime`` in ascending order (``1``), so the shortest
        ``runtime`` is first.

      - ``output`` sets the ``runtimeFromSimilarMovies`` field to the
        sum of the ``runtime`` values from the documents in a
        `range` window.

        - The `window` contains documents
          between a lower limit of ``-10`` and an upper limit of ``10``.
          The range is inclusive.

        - :group:`$sum` returns the sum of ``runtime`` values contained
          in a range of plus or minus 10 minutes of the current
          document's ``runtime`` value.

      .. _setWindowFields-time-range-window-examples:

      Time Range Window Examples

      Use a Time Range Window with a Positive Upper Bound

      The following example uses a
      `window` with a positive upper bound
      time range `unit` in
      `$setWindowFields`. The pipeline outputs an array of
      ``released`` values for each ``rated`` value that match the
      specified time range. In the example output, the
      ``recentReleases`` field shows the array of ``released`` values.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/time-range-window-positive-releases.snippet.time-range-window-positive-releases.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/time-range-window-positive-releases-output.sh
            :language: javascript

      .. include:: /includes/time-range-window-example-mflix.rst

      - The `window` contains documents
        between an ``unbounded`` lower limit and an upper limit set to
        ``10`` (10 months after the current document's ``released``
        value) using a time range `unit`.

      - :group:`$push` returns the array of ``released`` values
        for the documents between the beginning of the partition and the
        documents with ``released`` values inclusively in a range of the
        current document's ``released`` value plus ``10`` months.

      Use a Time Range Window with a Negative Upper Bound

      The following example uses a
      `window` with a negative upper bound
      time range `unit` in
      `$setWindowFields`. The pipeline outputs an array of
      ``released`` values for each ``rated`` value that match the
      specified time range. In the example output, the
      ``recentReleases`` field shows the array of ``released`` values.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/time-range-window-negative-releases.snippet.time-range-window-negative-releases.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/time-range-window-negative-releases-output.sh
            :language: javascript

      .. include:: /includes/time-range-window-example-mflix.rst

      - The `window` contains documents
        between an ``unbounded`` lower limit and an upper limit set to
        ``-10`` (10 months before the current document's ``released``
        value) using a time range `unit`.

      - :group:`$push` returns the array of ``released`` values
        for the documents between the beginning of the partition and the
        documents with ``released`` values inclusively in a range of the
        current document's ``released`` value minus ``10`` months.

      Comparison with Previous Values Example

      The following example uses ``$setWindowFields`` with the
      :group:`$shift` operator and the `$set` stage to compare
      fields in a collection. In the example output, the
      ``runtimeComparison`` field shows the comparison result.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/compare-previous-runtime.snippet.compare-previous-runtime.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/compare-previous-runtime-output.sh
            :language: javascript

      In the example:

      - ``partitionBy: "$rated"`` :ref:`partitions
        <setWindowFields-partitionBy>` the documents in the collection
        by ``rated`` so each rating's calculations are kept separate.

      - ``sortBy: { released: 1 }`` :ref:`sorts
        <setWindowFields-sortBy>` the documents in each partition by
        ``released`` in ascending order (``1``).

      - ``output.previousRuntime`` uses the :group:`$shift` operator to
        capture the ``runtime`` from the immediately preceding movie
        within the same rating.

      - `$set` adds a new field called
        ``runtimeComparison``, and sets that field's value to
        ``longer``, ``shorter``, or ``same`` based on the comparison to
        ``previousRuntime``.

   .. tab::
      :tabid: csharp

      The following ``WeatherMeasurement`` class represents documents in a
      collection of weather measurements:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/SetWindowFields.snippet.weather-measurement-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$setWindowFields``

         .. replacement:: method-name-and-link

            `SetWindowFields() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.SetWindowFields.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            uses the ``Rainfall`` and ``Temperature`` fields to compute
            the accumulated rainfall, moving average temperature, median
            temperature, and 90th percentile rainfall over the past
            month for each locality:

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/SetWindowFields.snippet.set-window-fields.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/SetWindowFieldsOutput.txt
            :language: json
            :visible: false

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-weather.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$setWindowFields`` 

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            calculates the average ``airTemperature.value`` and the total
            ``waveMeasurement.waves.height`` for each unique value of
            ``callLetters`` over the past month

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start setWindowFields
         :end-before: //end setWindowFields
         :language: javascript
         :dedent: 2

.. seealso::

   .. include:: /includes/fact-timeseries-example-aggregation-book.rst
