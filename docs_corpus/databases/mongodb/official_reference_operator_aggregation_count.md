==========================

# $count (aggregation stage)

## Definition

.. pipeline:: $count

   Passes a document to the next stage that contains a count of the
   number of documents input to the stage.

   .. note:: Other Uses of ``$count``

      This page describes the ``$count`` aggregation pipeline stage. You
      can also use ``$count`` in these other contexts:

      - :group:`$count (accumulator) <$count>`, which returns the number of
        documents in a group.
      - :window:`$count (window function) <$count>`, which is used in
        the `$setWindowFields` stage to return the number of
        documents in a particular window.

## Compatibility

.. |operator-method| replace:: ``$count``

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

`$count` has the following syntax:

```javascript
{ $count: <string> }
```

``<string>`` is the name of the output field which has the count
as its value. ``<string>`` must be a non-empty string, must not
start with ``$`` and must not contain the ``.`` character.

## Behavior

The return type is represented by the smallest type that can store
the final value of count: :bsontype:`integer <Int32>` →
:bsontype:`long <Int64>` → :bsontype:`double <Double>`

The `$count` stage is equivalent to the following
`$group` and `$project` sequence:

```javascript
db.collection.aggregate( [
   { $group: { _id: null, myCount: { $sum: 1 } } },
   { $project: { _id: 0 } }
] )
```

``myCount`` is the output field that stores the count.
You can specify another name for the output field.

If the input dataset is empty, ``$count`` doesn't return a result.

.. seealso::

   `db.collection.countDocuments()` wraps the `$group` 
   aggregation stage with a :group:`$sum` expression.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      .. include:: /includes/sample-data-usage.rst

      The following aggregation operation has two stages:

      #. The `$match` stage filters for documents where
         ``metacritic`` equals ``100`` to pass along only those
         documents to the next stage.

      #. The ``$count`` stage returns a count of the remaining
         documents in the aggregation pipeline and assigns the value
         to a field called ``perfect_score_count``.

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/aggregation/stages/count/perfect-score.snippet.count-perfect-score.js
            :language: javascript
            :category: usage example

         .. output:: /code-examples/tested/command-line/mongosh/aggregation/stages/count/perfect-score-output.sh
            :language: javascript

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-mflix-intro.rst

      The following ``Movie`` class models the documents in the
      ``sample_mflix.movies`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Movie.snippet.movie-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$count`` 

         .. replacement:: method-name-and-link 

            `Count() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Count.html>`__

         .. replacement:: stage-specific-info
         
         .. replacement:: method-description

            returns a count of all documents in the ``movies``
            collection where the ``metacritic`` field has the value
            ``100``:

         .. replacement:: more-method-description

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Count.snippet.count.cs
         :language: csharp
         :copyable: true
         :category: usage example

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$count``

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            counts the number of input documents from the
            ``sample_mflix.movies`` collection and returns a document containing
            the count
         
         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start count
         :end-before: //end count
         :language: javascript
         :dedent: 2
         

## Learn More

- `db.collection.countDocuments()`
- `$collStats`
- `db.collection.estimatedDocumentCount()`
- `count`
- `db.collection.count()`
