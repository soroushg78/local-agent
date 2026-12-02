==========================

# $group (aggregation stage)

  :description: Use the $group aggregation stage to group documents by a field or expression, then compute totals, averages, and other statistics for each group of documents.

.. dismissible-skills-card::
   :skill: Fundamentals of Data Transformation
   :url: https://learn.mongodb.com/skills?openTab=aggregation

## Definition

.. pipeline:: $group

   The $group stage combines multiple documents with the same field, fields, or
   expression into a single document according to a group key. The
   result is one document per unique group key.

   A group key is often a field, or group of fields. The group key can
   also be the result of an expression. Use the ``_id`` field in the
   ``$group`` pipeline stage to set the group key. See below for
   `usage examples`.

   In the ``$group`` stage output, the ``_id`` field is set to the
   group key for that document.

   The output documents can also contain additional fields that are
   set using `accumulator expressions`.

   .. note::

      `$group` does *not* order its output documents.

## Compatibility

.. |operator-method| replace:: ``$group``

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

The `$group` stage has the following prototype form:

```javascript
{
 $group:
   {
     _id: <expression>, // Group key
     <field1>: { <accumulator1> : <expression1> },
     ...
   }
 }
```

  :header-rows: 1
  :widths: 20 40

  * - Field
    - Description

  * - ``_id``
    - *Required.* The ``_id`` expression specifies the group key.
      If you specify an ``_id`` value of null, or any other
      constant value, the ``$group`` stage returns a single
      document that aggregates values across all of the input
      documents. :ref:`See the Group by Null example
      <null-example>`.

  * - ``field``
    - *Optional.* Computed using the
      `accumulator operators`.

The ``_id`` and the `accumulator operators`
can accept any valid ``expression``. For more information on
expressions, see `aggregation-expressions`.

## Considerations

### Performance

.. |stage| replace:: ``$group``

|stage| is a blocking stage, which causes the pipeline to wait for all
input data to be retrieved for the blocking stage before processing the
data. A blocking stage may reduce performance because it reduces
parallel processing for a pipeline with multiple stages. A blocking
stage may also use substantial amounts of memory for large data sets.

.. _accumulators-group:

### Accumulator Operator

The ``<accumulator>`` operator must be one of the following accumulator
operators:

.. _group-restrictions:

### Empty Field Name Restriction

The ``$group`` stage cannot include an accumulator expression
with an empty field name. See
:limit:`Empty Field Name $group Restriction` for details.

.. _group-memory-limit:

### ``$group`` and Memory Restrictions

If the `$group` stage exceeds 100 megabytes of RAM, MongoDB writes
data to temporary files. However, if the
`allowDiskUse` option is set to ``false``,
``$group`` returns an error. For more information, refer to
`aggregation pipeline limits`.

This behavior applies to the state of the ``$group`` stage itself.
Certain accumulators, such as :group:`$push` and :group:`$addToSet`,
can cause a single accumulated object to grow beyond the memory
threshold. These accumulators can't write temporary files to disk. If
the accumulated object exceeds the memory limit, the operation
returns an error even when the ``allowDiskUse`` option is ``true``.

.. _group-pipeline-optimization:

### ``$group`` Performance Optimizations

This section describes optimizations to improve the performance of
`$group`. There are optimizations that you can make manually
and optimizations MongoDB makes internally.

### Optimization to Return the First or Last Document of Each Group

If a pipeline `sorts` and `groups`
by the same field and the ``$group`` stage only uses the :group:`$first`
or :group:`$last` accumulator operator, consider adding an :ref:`index
<indexes>` on the grouped field which matches the sort order. In some
cases, the ``$group`` stage can use the index to quickly find the first
or last document of each group.

.. example::

   If the ``movies`` collection contains an index
   ``{ year: 1, title: 1 }``, the following pipeline can use that
   index to find the first document of each group:

   .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/index-optimization.snippet.index-optimization.js
      :language: javascript
      :category: usage example

### |sbe-title|

Starting in version 5.2, MongoDB uses the :ref:`slot-based execution
query engine <sbe-landing>` to execute `$group` stages
if either:

- ``$group`` is the first stage in the pipeline.

- All preceding stages in the pipeline can also be executed by the
  |sbe-short|.
  

For more information, see `agg-group-optimization-sbe`.

.. _ex-agg-group-stage:

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. _aggregation-group-count:

      Count the Number of Documents in a Collection

      .. include:: /includes/sample-data-usage.rst

      The following aggregation operation uses the `$group`
      stage to count the number of documents in the ``movies``
      collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/count-documents.snippet.count-documents.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/count-documents-output.sh
            :language: javascript

      This aggregation operation is equivalent to the following SQL
      statement:

      .. code-block:: sql

         SELECT COUNT(*) AS count FROM movies

      .. seealso::

         - `$count`
         - :group:`$count (aggregation accumulator) <$count>`

      .. _aggregation-group-distinct-values:

      Retrieve Distinct Values

      The following aggregation operation uses the `$group`
      stage to retrieve the distinct ``rated`` values from the
      ``movies`` collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/distinct-values.snippet.distinct-values.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/distinct-values-output.sh
            :language: javascript

      .. note::

         For example, ``$group`` operations of the following form can
         result in a ``DISTINCT_SCAN``:

         .. code-block:: javascript
            :copyable: false

            { $group : { _id : "$<field>" } }

         For more information on behavior for retrieving distinct
         values, see the
         `distinct command behavior`.

         To see whether your operation results in a
         ``DISTINCT_SCAN``, check your operation's
         `explain results`.

      Group by Rating

      The following aggregation operation groups documents by the
      ``rated`` field, calculating the total runtime per rating and
      returning only the ratings with a total runtime greater than or
      equal to 100000:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-rating.snippet.group-by-rating.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-rating-output.sh
            :language: javascript

      First Stage:
        The `$group` stage groups the documents by ``rated``
        to retrieve the distinct rating values. This stage returns the
        ``totalRuntime`` for each rating group.

      Second Stage:
        The `$match` stage filters the resulting documents to
        return only ratings with a ``totalRuntime`` greater than or
        equal to 100000.

      This aggregation operation is equivalent to the following SQL
      statement:

      .. code-block:: sql

         SELECT rated,
            Sum(runtime) AS totalRuntime
         FROM   movies
         GROUP  BY rated
         HAVING totalRuntime >= 100000

      .. seealso::

         `$match`

      .. _aggregation-group-count-sum-avg:

      Calculate Count, Sum, and Average

      Group by Year

      The following pipeline calculates the total runtime, average
      runtime, and movie count for each year before 1910:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-year.snippet.group-by-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-year-output.sh
            :language: javascript

      First Stage:
        The `$match` stage filters the documents to only
        pass movies released before 1910 to the next stage.

      Second Stage:
        The `$group` stage groups the documents by year and
        calculates the total runtime, average runtime, and total count
        of the documents in each group.

      Third Stage:
        The `$sort` stage sorts the results by the total
        runtime for each group in descending order.

      This aggregation operation is equivalent to the following SQL
      statement:

      .. code-block:: sql

         SELECT year,
                Sum(runtime) AS totalRuntime,
                Avg(runtime) AS averageRuntime,
                Count(*)     AS count
         FROM   movies
         WHERE  year < 1910
         GROUP  BY year
         ORDER  BY totalRuntime DESC

      .. seealso::

         - `$match`
         - `$sort`
         - `db.collection.countDocuments()` which wraps the
           `$group` aggregation stage with a
           :group:`$sum` expression.

      .. _null-example:

      Group by ``null``

      The following aggregation operation specifies a group ``_id`` of
      ``null``, calculating the total runtime, average runtime, and
      count of all documents in the collection.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-null.snippet.group-by-null.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-by-null-output.sh
            :language: javascript

      This aggregation operation is equivalent to the following SQL
      statement:

      .. code-block:: sql

         SELECT Sum(runtime) AS totalRuntime,
                Avg(runtime) AS averageRuntime,
                Count(*)     AS count
         FROM   movies

      .. seealso::

         - `$count`
         - `db.collection.countDocuments()` which wraps the
           `$group` aggregation stage with a
           :group:`$sum` expression.

      .. _aggregation-pivot-data:

      Pivot Data

      Group Titles by Year

      The following aggregation operation pivots the data in the
      ``movies`` collection to group titles by year:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-titles-by-year.snippet.group-titles-by-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-titles-by-year-output.sh
            :language: javascript

      .. _group-stage-pivot-using-ROOT:

      Group Documents by Year

      The following aggregation operation groups documents by year:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-documents-by-year.snippet.group-documents-by-year.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/group/group-documents-by-year-output.sh
            :language: javascript

      First Stage:
        `$match` filters the documents to only pass movies
        released before 1910 to the next stage.

      Second Stage:
        `$group` uses the :variable:`$$ROOT <ROOT>`
        system variable to group the entire documents by year.

      Third Stage:
        `$addFields` adds a field to the output containing
        the total runtime of movies for each year.

        .. note::

           The resulting documents must not exceed the
           :limit:`BSON Document Size` limit of 16 mebibytes.

      Fourth Stage:
        `$sort` sorts the resulting documents by ``_id``
        in ascending order.

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$group``

         .. replacement:: method-name-and-link

            `Group() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Group.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            groups documents by the value of their ``Rated`` field.
            Each group's rating is shown in a field named ``Rating``
            in each output document. Each output document also
            contains fields named ``TotalRuntime``, ``MedianRuntime``,
            and ``NinetiethPercentileRuntime``, which store the total,
            median, and 90th percentile runtime values for movies in
            each group.

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/Group.snippet.group.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/GroupOutput.txt
            :language: json
            :visible: false

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$group``

         .. replacement:: stage-specific-info
         
         .. replacement:: method-description

            groups documents by the value of their ``rated`` field. Each output
            document contains a ``rating`` field that stores each group's
            rating. Each output document also contains a field named
            ``totalRuntime`` that stores the total runtime of all movies in the
            group

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start group
         :end-before: //end group
         :language: javascript
         :dedent: 2

## Learn More

The `agg-example-group-data` tutorial provides an extensive example
of the `$group` operator in a common use case.

To learn more about related pipeline stages, see the `$addFields`
guide.
