.. _aggregation:

# Aggregation Operations

.. dismissible-skills-card::
   :skill: Fundamentals of Data Transformation
   :url: https://learn.mongodb.com/skills?openTab=aggregation

Aggregation operations process multiple documents and return computed
results. You can use aggregation operations to:

- Group values from multiple documents.
- Compute a single result from the grouped data.
- Analyze data changes over time.
- Query the most up-to-date version of your data. 

The aggregation operators in MongoDB let you run analytics on your
cluster without moving data to another platform.

## Get Started

To perform aggregation operations, you can use:

- `Aggregation pipelines`, the
  preferred method.
- :ref:`Single purpose aggregation methods
  <single-purpose-agg-methods>`, which have less functionality than an
  aggregation pipeline.

.. |page-topic| replace:: :atlas:`run aggregation pipelines in the UI </atlas-ui/agg-pipeline>`

.. _aggregation-pipeline-intro:

## Aggregation Pipelines

An aggregation pipeline consists of one or more :ref:`stages
<aggregation-pipeline-operator-reference>` that process documents. These 
documents can come from a collection, a view, or a specially designed stage. 

Each stage performs an operation on the input documents. For example, a stage 
can `$filter` documents, `$group` documents, and calculate 
values. The documents that a stage outputs are then passed to the next stage in 
the pipeline.

An aggregation pipeline can return results for groups of documents. You can also 
update documents with an aggregation pipeline using the stages shown in 
`updates-agg-pipeline`.

> **Note:** 

   Aggregation pipelines run with the
   `db.collection.aggregate()` method do not modify documents in
   a collection, unless the pipeline contains a `$merge` or
   `$out` stage.

### Aggregation Pipeline Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The following pipeline finds the top three directors who have directed
the most movies in the database.

Use a `$match` stage to filter to movies that have directors
listed (excluding documents where the directors field is null or empty):

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.match-stage.js
   :language: javascript
   :category: usage example

The ``$match`` stage reduces the number of documents in our pipeline by 
filtering out movies without director information. Next, use
`$unwind` to deconstruct the directors array so you can
count movies per individual director:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.unwind-stage.js
   :language: javascript
   :category: usage example

Use `$group` to group documents by director name and count
each director's movies:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.group-stage.js
   :language: javascript
   :category: usage example

Use `$sort` to order the remaining documents in descending
order by movie count:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.sort-stage.js
   :language: javascript
   :category: usage example

Use `$limit` to return the top three directors:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.limit-stage.js
   :language: javascript
   :category: usage example

The full pipeline:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/run-pipeline.snippet.full-pipeline.js
   :language: javascript
   :category: usage example

The pipeline returns these results:

code-examples/tested/command-line/mongosh/aggregation/pipelines/full-pipeline/output.sh
   :language: javascript
   :category: example return object

For runnable examples containing sample input documents, see
`aggregation-pipeline-examples`.

To learn more about aggregation pipelines, see
`aggregation-pipeline`.

.. _single-purpose-agg-methods:

## Single Purpose Aggregation Methods

Single purpose aggregation methods aggregate documents from a single
collection. These methods have less functionality than an aggregation
pipeline.

.. toctree::
   :titlesonly:
   :hidden:

   Aggregation Pipeline </core/aggregation-pipeline>
   Reference </reference/aggregation>
   Map-Reduce </core/map-reduce>
