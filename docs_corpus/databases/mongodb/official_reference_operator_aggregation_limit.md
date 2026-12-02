==========================

# $limit (aggregation stage)

.. dismissible-skills-card::
   :skill: Fundamentals of Data Transformation
   :url: https://learn.mongodb.com/skills?openTab=aggregation

## Definition

.. pipeline:: $limit

   Limits the number of documents passed to the next stage in the
   :term:`pipeline`.

## Compatibility

.. |operator-method| replace:: ``$limit``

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

The `$limit` stage has the following prototype form:

```javascript
{ $limit: <positive 64-bit integer> }
```

`$limit` takes a positive integer that specifies the
maximum number of documents to pass along.

> **Note:** 

   The `$limit` pipeline aggregation has a 64-bit integer
   limit. MongoDB returns an invalid argument error when values exceed
   this limit.

## Behavior

### Using $limit with Sorted Results

If using the `$limit` stage with any of:

- the `$sort` aggregation stage,
- the `~cursor.sort()` method, or
- the ``sort`` field to the `findAndModify` command or the
  `~db.collection.findAndModify()` shell method,

be sure to include at least one field in your sort that contains
unique values, before passing results to the `$limit` stage.

Sorting on fields that contain duplicate values may return an
inconsistent sort order for those duplicate fields over multiple
executions, especially when the collection is actively receiving writes.

The easiest way to guarantee sort consistency is to include the
``_id`` field in your sort query.

See the following for more information on each:

- :ref:`Consistent sorting with $sort (aggregation)
  <sort-aggregation-consistent-sorting>`
- :ref:`Consistent sorting with the sort() shell method
  <sort-cursor-consistent-sorting>`
- :ref:`Consistent sorting with the findAndModify command
  <findandmodify-command-consistent-sorting>`
- :ref:`Consistent sorting with the findAndModify() shell method
  <findandmodify-method-consistent-sorting>`

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      Consider the following example:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/limit/limit-movies.snippet.limit-movies.js
         :language: javascript
         :category: usage example

      This operation returns only the first 5 documents passed to it
      by the pipeline. `$limit` has no effect on the content
      of the documents it passes.

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$limit``

         .. replacement:: method-name-and-link

            `Limit() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Limit.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            sorts movies by title and limits the result to the
            first ``5`` documents:

         .. replacement:: more-method-description

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/csharp/driver/Aggregation/Builders/Limit.snippet.limit.cs
            :language: csharp
            :category: usage example

         .. output:: /code-examples/tested/csharp/driver/Aggregation/Builders/OutputFiles/LimitOutput.txt
            :language: json

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$limit`` 
        
         .. replacement:: stage-specific-info

         .. replacement:: method-description

            limits the number of returned documents to ``10``

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start limit
         :end-before: //end limit
         :language: javascript
         :dedent: 2

> **Note:** 

   .. include:: /includes/fact-agg-sort-limit.rst

## Learn More

To learn how to use `$limit` in a full example, see the `agg-example-filter-data` tutorial.
