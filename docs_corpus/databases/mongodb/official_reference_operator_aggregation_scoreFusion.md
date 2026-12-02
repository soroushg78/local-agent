==========================

# $scoreFusion (aggregation)

> **Note:** 

   ``$scoreFusion`` is only available for deployments that use MongoDB
   8.3+. 

## Definition

.. pipeline:: $scoreFusion

   ``$scoreFusion`` first executes all input pipelines independently and then
   de-duplicates and combines the input pipeline results into a final scored
   results set.

   ``$scoreFusion`` outputs a ranked set of documents based on the scores of
   the documents and weights from their input pipelines. You can specify
   an arithmetic expression to compute the score based on the input
   scores from the pipeline stage. By default, it uses the average of
   the scores for the documents from the different input pipeline stages.

   Use ``$scoreFusion`` to search for documents in a single collection based on
   multiple criteria and retrieve a final scored result set that factors in
   all specified criteria.

## Syntax

The stage has the following syntax:

```javascript
{ $scoreFusion: { 
    input: {
      pipelines: { 
            <input-pipeline-name>: <expression>,
            <input-pipeline-name>: <expression>,
            ...
      },
      normalization: "none|sigmoid|minMaxScaler"
    },
    combination: { 
      weights: {
            <input-pipeline-name>: <numeric expression>,
            <input-pipeline-name>: <numeric expression>,
            ...
      },
      method: "avg|expression",
      expression: <expression>
    }
} }
```

### Fields

``$scoreFusion`` takes the following fields:

## Behavior

### Collections

You can only use ``$scoreFusion`` with a single collection. You cannot use this
aggregation stage at a database scope. 

### De-Duplication

``$scoreFusion`` de-duplicates the results across multiple input pipelines in the
final output. Each unique input document appears at most once in the
``$scoreFusion`` output, regardless of the number of times that the document
appears in input pipeline outputs. 

.. _scoreFusion-input-pipelines:

### Input Pipelines

Each ``input`` pipeline must be both a Selection Pipeline and a Scoring Pipeline. 

### Selection Pipeline

A Selection Pipeline retrieves a set of documents from a collection without
performing any modifications after retrieval. ``$scoreFusion`` compares documents
across different input pipelines which requires that all input pipelines output
the same unmodified documents. 

A selection pipeline must only contain the following stages:

### Scoring Pipeline

A scoring pipeline sorts or orders documents based on the score of the
documents. ``$scoreFusion`` uses the order of scored pipeline results to
influence the output scores. Scoring pipelines must meet one of the
following criteria: 

- Begin with one of the following ordered stages:

  - `$search`
  - `$vectorSearch`
  - `$match` with legacy text search

- Contain an explicit `$score` stage if the preceding pipeline
  doesn't inherently return a score. For example, `$geoNear`
  returns a distance rather than a score, so it requires an explicit
  ``$score`` stage.

.. _scoreFusion-pipeline-names:

### Input Pipeline Names

Pipeline names in ``input`` must meet the following restrictions:

- Must not be an empty string
- Must not start with a ``$``
- Must not contain the ASCII null character delimiter ``\0`` anywhere in the string
- Must not contain a ``.``

.. _scoreFusion-scoreDetails:

### scoreDetails

If you set ``scoreDetails`` to ``true``, ``$scoreFusion`` creates a
``scoreDetails`` metadata field for each document. The ``scoreDetails`` field
contains information about the final ranking. 

> **Note:** 

   When you set ``scoreDetails`` to ``true``, ``$scoreFusion`` sets the
   ``scoreDetails`` metadata field for each document. By default, it
   doesn't automatically output the ``scoreDetails`` metafield.

   To view the ``scoreDetails`` metadata field, you must explicitly set
   it through the `$meta` expression in a stage like
   `$project`, `$addFields`, or `$set`.

The ``scoreDetails`` field contains the following subfields:

Each array entry in the ``details`` field contains the following subfields:

> **Note:** 

   MongoDB does not guarantee any specific output format for
   ``scoreDetails``. 

.. example:: 

   The following code blocks show the ``scoreDetails`` field for a
   ``$scoreFusion`` operation with ``$search``, ``$vectorSearch``, and ``$match``
   input pipelines:

   .. code-block:: js
      :copyable: false

      scoreDetails: {
      value: 7.847857250621068,
      description: 'the value calculated by combining the scores (either normalized or raw) across input pipelines from which this document is output from:',
      normalization: 'sigmoid',
      combination: {
        method: 'custom expression',
        expression: "{ string: { $sum: [ { $multiply: [ '$$searchOne', 10 ] }, '$$searchTwo' ] } }"
      },
      details: [
        {
          inputPipelineName: 'searchOne',
          inputPipelineRawScore: 0.7987099885940552,
          weight: 1,
          value: 0.6896984675751023,
          details: []
        },
        {
          inputPipelineName: 'searchTwo',
          inputPipelineRawScore: 2.9629626274108887,
          weight: 1,
          value: 0.950872574870045,
          details: []
        }
      ]
    }

### Explain Results

MongoDB converts ``$scoreFusion`` operations into a set of existing aggregation
stages that, in combination, compute the output result prior to query execution.
The `Explain Results` for a ``$scoreFusion`` operation
show the full execution of the underlying aggregation stages that
``$scoreFusion`` uses to compose the final result. 

## Examples

This example uses a collection with embeddings and text fields. Create 
``search`` and ``vectorSearch`` type indexes on the collection. 

The following index definition automatically indexes all the 
dynamically indexable fields in the collection for running
`$search` queries against the indexed fields.

```js
db.embedded_movies.createSearchIndex(
   "<INDEX_NAME>",
   {
      mappings: { dynamic: true }
   }
)
```

The following index definition indexes the field with the embeddings in
the collection for running `$vectorSearch` queries against
that field. 

```js
db.embedded_movies.createSearchIndex(
   "<INDEX_NAME>", 
   "vectorSearch", 
   {
      "fields": [
         {
            "type": "vector",
            "path": "<FIELD_NAME>",
            "numDimensions": <NUMBER_OF_DIMENSIONS>,
            "similarity": "dotProduct"
         }
      ]
   }
);
```

The following aggregation pipeline uses ``$scoreFusion`` with the following input
pipelines:

```js
db.embedded_movies.aggregate( [
   {
      $scoreFusion: {
         input: {
            pipelines: {
               searchOne: [
                  {
                     "$vectorSearch": {
                        "index": "<INDEX_NAME>",
                        "path": "<FIELD_NAME>",
                        "queryVector": <QUERY_EMBEDDINGS>,
                        "numCandidates": <NUMBER_OF_NEAREST_NEIGHBORS_TO_CONSIDER>,
                        "limit": <NUBMER_OF_DOCUMENTS_TO_RETURN>
                     }
                  }
               ],
               searchTwo: [
                  {
                     "$search": {
                        "index": "<INDEX_NAME>",
                        "text": {
                           "query": "<QUERY_TERM>",
                           "path": "<FIELD_NAME>"
                        }
                     }
                  },
               ]
            },
            normalization: "sigmoid"
         },
         combination: {
            method: "expression",
            expression: {
               $sum: [
                 {$multiply: [ "$$searchOne", 10]}, "$$searchTwo"
               ]
            }
         },
         "scoreDetails": true
      }
   },
   {
      "$project": {
         _id: 1,
         title: 1,
         plot: 1,
         scoreDetails: {"$meta": "scoreDetails"}
      }
   },
   { $limit: 20 }
] )
```

This pipeline performs the following actions:

- Executes the ``input`` pipelines 
- Combines the returned results
- Outputs the first 20 documents which are the top 20 ranked results of
  the ``$scoreFusion`` pipeline
