=========================

# $rankFusion (aggregation)

> **Note:** 

   ``$rankFusion`` is only available for deployments that use MongoDB
   8.0 or later.

## Definition

.. pipeline:: $rankFusion

   ``$rankFusion`` first executes all input pipelines independently and then
   de-duplicates and combines the input pipeline results into a final ranked
   results set.

   ``$rankFusion`` outputs a ranked set of documents based on the ranks the
   input documents appear in their input pipelines and the pipeline weights.
   This stage uses the `Reciprocal Rank Fusion` algorithm
   to rank the combined results of the input pipelines.

   Use ``$rankFusion`` to search for documents in a single collection based on
   multiple criteria and retrieve a final ranked results set that factors in
   all specified criteria.

## Syntax

The stage has the following syntax:

```javascript
{ $rankFusion: { 
    input: {
         pipelines: { 
             <myPipeline1>: <expression>,
             <myPipeline2>: <expression>,
             ...
         }
     },
     combination: { 
         weights: {
             <myPipeline1>: <numeric expression>,
             <myPipeline2>: <numeric expression>,
             ...
         }
     },
     scoreDetails: <bool>
 } }
```

### Command Fields

``$rankFusion`` takes the following fields:

## Behavior

### Collections

You can only use ``$rankFusion`` with a single collection. You cannot use this
aggregation stage at a database scope. 

### De-Duplication

``$rankFusion`` de-duplicates the results across multiple input pipelines in the
final output. Each unique input document appears at most once in the
``$rankFusion`` output, regardless of the number of times that the document
appears in input pipeline outputs. 

.. _rankFusion-input-pipelines:

### Input Pipelines

Each ``input`` pipeline must be both a Selection Pipeline and a Ranked Pipeline. 

### Selection Pipeline

A Selection Pipeline retrieves a set of documents from a collection without
performing any modifications after retrieval. ``$rankFusion`` compares documents
across different input pipelines which requires that all input pipelines output
the same unmodified documents. 

> **Note:** 

   If you want to modify the documents that you search for with ``$rankFusion``,
   perform those modifications after the ``$rankFusion`` stage. 

A selection pipeline must only contain the following stages:

### Ranked Pipeline

A ranked pipeline sorts or orders documents. ``$rankFusion`` uses the order of
ranked pipeline results to influence the output ranking. Ranked pipelines must
meet one of the following criteria:

- Begin with one of the following ordered stages:

  - `$search`
  - `$vectorSearch`
  - `$geoNear`

- Contain an explicit `$sort` stage.

.. _rankFusion-pipeline-names:

### Input Pipeline Names

Pipeline names in ``input`` must meet the following restrictions:

- Must not be an empty string
- Must not start with a ``$``
- Must not contain the ASCII null character delimiter ``\0`` anywhere in the string
- Must not contain a ``.``

.. _rankFusion-rrf:

### Reciprocal Rank Fusion (RRF) Formula

``$rankFusion`` orders results according to the Reciprocal Rank Fusion (RRF)
Formula. This stage places the RRF score for each document in the ``score``
metadata field of the output results. The RRF formula ranks documents with a
combination of the following factors:

- The placement of documents in input pipeline results
- The number of times that a document appears in different input pipelines
- The ``weights`` of input pipelines.

For example, if a document has a high ranking in multiple pipeline result sets,
the RRF score for that document would be higher than if that same document has
the same ranking in some input pipelines, but is not present (or has a
lower ranking) in the other pipelines

The Reciprocal Rank Fusion (RRF) Formula is equivalent to the following
algebraic operation:

> **Note:** 

   In this formula, 60 is a sensitivity parameter that MongoDB determined. 

The below table contains the variables that the RRF formula uses:

Each term in the summation represents the appearance of a document ``d`` in one
of the ``input`` pipelines. The total RRF score for ``d`` is the summation of
each of these terms across all the input pipelines that ``d`` appears in. 

### RRF Calculation Example

Consider a ``$rankFusion`` pipeline stage with one ``$search`` and one
``$vectorSearch`` input pipeline. 

All input pipelines output the same 3 documents: ``Document1``, ``Document2``,
and ``Document3``. 

The ``$search`` pipeline ranks the documents in the following order:

1. ``Document3``
2. ``Document2``
3. ``Document1``

The ``$vectorSearch`` pipeline ranks the documents in the following order:

1. ``Document1``
2. ``Document2``
3. ``Document3``. 

``rankFusion`` computes the RRF score for ``Document1`` through the following
operation:

```none
RRFscore(Document1) = 1/(60 + search_rank_of_Document1) + (1/(60 + vectorSearch_rank_of_Document1))
RRFscore(Document1) = 1/63 + 1/61
RRFscore(Document1) = 0.0322664585
```

The ``score`` metadata field for ``Document1`` is ``0.0322664585``. 

.. _rankFusion-scoreDetails:

### scoreDetails

If you set ``scoreDetails`` to ``true``, ``$rankFusion`` creates a
``scoreDetails`` metadata field for each document. The ``scoreDetails`` field
contains information about the final ranking. 

> **Note:** 

   When you set ``scoreDetails`` to ``true``, ``$rankFusion`` sets the
   ``scoreDetails`` metadata field for each document but does not automatically
   output the ``scoreDetails`` metafield.

   To view the ``scoreDetails`` metadata field, you must either:

   - use a `$project` stage after ``$rankFusion`` to project the
     ``scoreDetails`` field

   - use a `$addFields` stage after ``$rankFusion`` to add the
     ``scoreDetails`` field to your pipeline output

The ``scoreDetails`` field contains the following subfields:

Each array entry in the ``details`` field contains the following subfields:

> **Note:** 

   MongoDB does not guarantee any specific output format for
   ``scoreDetails``. 

For example, the following code blocks shows the ``scoreDetails`` field for a
``$rankFusion`` operation with ``$search``, ``$vectorSearch``, and ``$match``
input pipelines:

```js
{
   value: 0.030621785881252923,
   description: "value output by reciprocal rank fusion algorithm, computed as sum of weight * (1 / (60 + rank)) across input pipelines from which this document is output, from:"
   details: [
         {
            inputPipelineName: 'search',
            rank: 2,
            weight: 1,
            value: 0.3876491287,
            description: "sum of:",
            details: [... omitted for brevity in this example ...]
         },
         {
            inputPipelineName: 'vector',
            rank: 9,
            weight: 3,
            value: 0.7793490886688232,
            details: [ ]
         },
         {
            inputPipelineName: 'match',
            rank: 10,
            weight: 1,
            details: []
         }
   ]
 }
```

### Explain Results

MongoDB converts ``$rankFusion`` operations into a set of existing aggregation
stages that, in combination, compute the output result before query execution.
The `Explain Results` for a ``$rankFusion`` operation
show the full execution of the underlying aggregation stages that
``$rankFusion`` uses to compose the final result. 

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. tabs-drivers::

   .. tab::
      :tabid: shell

      This example uses the ``embedded_movies`` collection from the
      ``sample_mflix`` sample database. The collection contains embeddings
      and text fields. Create ``search`` and ``vectorSearch`` type indexes
      on the collection.

      The following index definition automatically indexes all the 
      dynamically indexable fields in the collection for running
      `$search` queries against the indexed fields.

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/rankFusion/create-search-index.snippet.rankfusion-search-index.js
         :language: javascript
         :category: usage example
         :caption: search Index

      The following index definition indexes the field with the embeddings in
      the collection for running `$vectorSearch` queries against
      that field. 

      .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/stages/rankFusion/create-vector-index.snippet.rankfusion-vector-index.js
         :language: javascript
         :category: usage example
         :caption: vectorSearch Index

      The following aggregation pipeline uses ``$rankFusion`` with the following input
      pipelines:

      .. list-table::
         :header-rows: 1
         :widths: 20 20 60
      
         * - Pipeline
  
           - Number of Documents Returned

           - Description

         * - ``searchOne``

           - 20

           - Runs a vector search on the field indexed as ``vector`` type for
             the term specified as embeddings. The query considers up to 500
             nearest neighbors, but limits the results to 20 documents.

         * - ``searchTwo``

           - 20

           - Runs a full-text search for the same term and limits the results to
             20 documents. 

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/rankFusion/rank-fusion-pipeline.snippet.rankfusion-pipeline.js
            :language: javascript
            :category: usage example
            :linenos:

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/rankFusion/rank-fusion-pipeline-output.sh
            :language: javascript

      This operation performs the following actions:

      - Executes the ``input`` pipelines 
      - Combines the returned results
      - Outputs the first 20 documents which are the top 20 ranked results of
        the ``$rankFusion`` pipeline

   .. tab::
      :tabid: csharp

      .. include:: /includes/driver-examples/csharp/aggregation/sample-data-movie.rst

      .. include:: /includes/driver-examples/csharp/aggregation/method-intro.rst

         .. replacement:: stage-name

            ``$rankFusion`` 

         .. replacement:: method-name-and-link 

            `RankFusion() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.RankFusion.html>`__

         .. replacement:: stage-specific-info
         
            Before running the following example, you must create a MongoDB
            Search index named ``default``. Include the following code in your
            application to create a search index on the ``movies`` collection:

            .. literalinclude:: /includes/driver-examples/csharp/aggregation/BuildersExamples.cs
               :start-after: // start rankFusionIndex
               :end-before: // end rankFusionIndex
               :language: csharp
               :dedent:

         .. replacement:: method-description

            executes two pipelines, ``searchPlot`` and ``searchGenre``,
            that perform `$search` operations by using the ``default`` search index. The
            ``$rankFusion`` stage then ranks the search results based on each ``$search``
            pipeline's assigned weight and returns the ordered results. The pipeline includes
            the ``scoreDetails`` field in the return documents by enabling the ``ScoreDetails``
            option in the ``RankFusionOptions`` instance passed to the ``RankFusion()`` method.

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/csharp/aggregation/BuildersExamples.cs
         :start-after: // start rankFusion
         :end-before: // end rankFusion
         :language: csharp
         :dedent:

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$rankFusion`` 
        
         .. replacement:: stage-specific-info

            Before running the following example, you must create a MongoDB
            Search index named ``default``. Include the following code in your
            application to create a search index on the ``movies`` collection:

            .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
               :start-after: //start rf index
               :end-before: //end rf index
               :language: javascript
               :dedent: 2 

         .. replacement:: method-description

            executes two pipelines, ``searchPlot`` and ``searchGenre``, that
            perform `$search` operations by using the ``default``
            search index. The ``$rankFusion`` stage then ranks the search
            results based on each ``$search`` pipeline's assigned weight and
            returns the ordered results. The `$addFields` stage
            includes the ``scoreDetails`` field in the return documents

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start rankFusion
         :end-before: //end rankFusion
         :language: javascript
         :dedent: 2
