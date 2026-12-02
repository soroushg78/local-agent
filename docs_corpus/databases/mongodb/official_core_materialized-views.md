.. _manual-materialized-views:

# On-Demand Materialized Views

> **Note:** Disambiguation

   This page discusses on-demand materialized views. For discussion of
   standard views, see `views-landing-page`.

   To understand the differences between the view types, see
   `materialized-view-compare`.

An on-demand materialized view is a pre-computed aggregation pipeline
result that is stored on and read from disk. On-demand materialized
views are typically the results of a `$merge` or
`$out` stage.

.. _materialized-view-compare:

## Comparison with Standard Views

MongoDB provides two different view types: **standard views** and
**on-demand materialized views**. Both view types return the results
from an aggregation pipeline.

- Standard views are computed when you read the view, and are not stored
  to disk.

- On-demand materialized views are stored on and read from disk. They
  use a `$merge` or `$out` stage to update the saved
  data. 

  .. note:: 

     When using `$merge`, you can use :ref:`change streams
     <changeStreams>` to watch for changes on the materialized view.
     When using `$out`, you can't watch for changes on the
     materialized view. 

### Indexes

Standard views use the indexes of the underlying collection. As a
result, you cannot create, drop or re-build general indexes on a standard view
directly, nor get a list of general indexes on the view. 

MongoDB stores search indexes and vector search indexes on disk. Accordingly,
you can create :atlas:`{+fts+} indexes
</atlas-search/transform-documents-collections/>` and :atlas:`{+avs+}
indexes </atlas-vector-search/transform-documents-collections/>` on compatible
views that contain only the following stages:

- `$addFields`
- `$set`
- `$match` wrapping an `$expr` operation

You can also create indexes directly on on-demand materialized views because
MongoDB stores those indexes on disk. 

### Performance

On-demand materialized views provide better read performance than
standard views because they are read from disk instead of computed as
part of the query. This performance benefit increases based on the
complexity of the pipeline and size of the data being aggregated.

On {+atlas+}, {+atlas-sp+} can also maintain a streaming materialized
view that updates continuously as source data changes. To learn more,
see :atlas:`Streaming Materialized Views
</atlas-stream-processing/streaming-materialized-views/>`.

.. _create-view-atlas:

## Create a Materialized View in the {+atlas+} UI

The example in this section uses the :atlas:`sample training dataset 
</sample-data/sample-training/>`. To learn how to load the sample dataset 
into your {+atlas+} deployment, see :atlas:`Load Sample Data 
</sample-data/#std-label-load-sample-data>`.

To create a materialized view in the {+atlas+} UI, follow these
steps:

.. procedure:: 
   :style: normal

   .. include:: /includes/atlas-nav/steps-db-deployments-page.rst

   .. step:: Navigate to the collection

      a. For the cluster that contains the sample data,
         click :guilabel:`Browse Collections`.
      #. In the left navigation pane, select the
         :guilabel:`sample_training` database.
      #. Select the :guilabel:`grades` collection.

   .. step:: Click the :guilabel:`Aggregation` tab

   .. step:: Click :guilabel:`Add Stage`

   .. step:: Select an aggregation stage from the :guilabel:`Select` drop-down menu

      The aggregation stage transforms the data that you want to save as
      a view. To learn more about available aggregation stages, see 
      `aggregation-pipeline-operator-reference`.

      For this example, add a new field with the `$set` stage:

      a. Select `$set` from the :guilabel:`Select` drop-down
         menu.
      #. Add the following syntax to the aggregation pipeline 
         editor to create an average score across all ``score``
         values in the ``scores`` array within the ``grades``
         collection:

         .. code-block:: javascript

            {
              averageScore: { $avg: "$scores.score" }
            }

         {+atlas+} adds the ``averageScore`` value to each document.

   .. step:: Click :guilabel:`Add Stage`

   .. step:: Add the ``$out`` stage
      
      a. Select the `$out` stage from the :guilabel:`Select`
         drop-down menu.
      #. Add the following syntax to the aggregation pipeline
         to write the results of the pipeline to the ``myView``
         collection in the ``sample_training`` database:

         .. code-block:: javascript

            'myView'

      #. Click :guilabel:`Save Documents`.

      The `$out` stage writes the results of the
      aggregation pipeline to the specified collection, which creates
      the view. To learn more, see `$out`.

      Refresh the list of collections to see the ``myView`` collection.

      To learn how to query the ``myView`` collection in the {+atlas+}
      UI, see :atlas:`View, Filter, and Sort Documents 
      </atlas-ui/documents/#view--filter--and-sort-documents>` in the
      {+atlas+} documentation.

## Example

The example uses the ``movies`` collection from the
:atlas:`sample_mflix </sample-data/sample-mflix/>` dataset.
To learn how to load sample data, see
:atlas:`Load Sample Data </sample-data/#std-label-load-sample-data>`.

### 1. Define the On-Demand Materialized View

The following ``updateMovieStats`` function defines a
``movieYearStats`` materialized view that contains the
count and average IMDb rating of movies by year. The function
accepts a ``startYear`` parameter to update statistics for
movies released from that year forward.

code-examples/tested/command-line/mongosh/aggregation/stages/merge/materialized-view-define.snippet.define-update-function.js
   :language: javascript
   :copyable: true
   :category: usage example

- The `$match` stage filters movies to process only
  those with a ``year`` value greater than or equal to
  ``startYear``.

- The `$group` stage groups movies by ``year``. The
  documents output by this stage have the form:

  .. code-block:: javascript
     :copyable: false

     { "_id" : <year>, "movieCount" : <num>, "avgRating" : <num> }

- The `$merge` stage writes the output to the
  ``movieYearStats`` collection.

  The stage matches `on` the ``_id`` field and
  checks if each aggregation result
  `matches` an existing document:

  - `When there is a match` (that is, a
    document with the same year already exists in the
    collection), the stage :ref:`replaces the existing document
    <merge-whenMatched-replace>` with the document from the
    aggregation results.

  - `When there isn't a match`, the
    stage inserts the document from the aggregation results into
    the collection (the default behavior when not matched).

### 2. Perform Initial Run

For the initial run, pass in a starting year to populate
``movieYearStats`` with data from that year forward:

code-examples/tested/command-line/mongosh/aggregation/stages/merge/materialized-view-initial-run.snippet.initial-run.js
   :language: javascript
   :copyable: true
   :category: usage example

After the initial run,
``db.movieYearStats.find().sort( { _id: 1 } )`` returns
documents like the following:

```javascript
{ "_id" : 2015, "movieCount" : <num>, "avgRating" : <num> }
{ "_id" : 2016, "movieCount" : <num>, "avgRating" : <num> }
{ "_id" : 2017, "movieCount" : <num>, "avgRating" : <num> }
```

### 3. Refresh Materialized View

Assume a new movie is added to the ``movies`` collection
for 2016:

code-examples/tested/command-line/mongosh/aggregation/stages/merge/materialized-view-seed.snippet.add-movie.js
   :language: javascript
   :copyable: true
   :category: usage example

To refresh ``movieYearStats`` for 2016 onward, run the
function with a ``startYear`` of ``2016``:

code-examples/tested/command-line/mongosh/aggregation/stages/merge/materialized-view-refresh-run.snippet.refresh-run.js
   :language: javascript
   :copyable: true
   :category: usage example

The updated ``movieYearStats`` reflects the new movie in the
``movies`` collection.
``db.movieYearStats.find().sort( { _id: 1 } )`` returns:

```javascript
{ "_id" : 2015, "movieCount" : <num>, "avgRating" : <num> }
{ "_id" : 2016, "movieCount" : <num>, "avgRating" : <num> }
{ "_id" : 2017, "movieCount" : <num>, "avgRating" : <num> }
```

## Additional Information

The `$merge` stage:

- Can output to a collection in the same or different database.

- Creates a new collection if the output collection does not already
  exist.

- Can incorporate results (insert new documents, merge documents,
  replace documents, keep existing documents, fail the operation,
  process documents with a custom update pipeline) into an existing
  collection.

- Can output to a sharded collection. Input collection can
  also be sharded.

See `$merge` for:

- More information on `$merge` and available options

- Example: `merge-mat-view-init-creation`

- Example: `merge-mat-view-refresh`

- Example: `merge-mat-view-insert-only`
