==========================

# $score (aggregation)

.. versionadded:: 8.2 

## Definition

.. pipeline:: $score

   ``$score`` computes and returns a new score as metadata. It also
   optionally normalizes the input scores, by default to a range between
   zero and one. 

## Syntax

The stage has the following syntax:

```javascript
{ 
  $score: { 
    score: <expression>,
    scoreDetails: <boolean>,
    normalization: "none|sigmoid|minMaxScaler",
    weight: <expression>
  } 
}
```

## Fields

``$score`` takes the following fields:

## Behavior

The output documents from a `$score` are the same as the input
documents, but includes additional computed score as metadata. 

If you specify multiple `$score` stages in the pipeline, the
last `$score` stage in the pipeline overrides the score
metadata from previous `$score` stages.

.. _score-scoreDetails:

### scoreDetails

If you set ``scoreDetails`` to ``true``, ``$score`` creates a
``scoreDetails`` metadata field for each document. The ``scoreDetails`` field
contains information about the final ranking. 

> **Note:** 

   When you set ``scoreDetails`` to ``true``, ``$score`` sets the
   ``scoreDetails`` metadata field for each document but does not automatically
   output the ``scoreDetails`` metafield.

   To view the ``scoreDetails`` metadata field, you must either:

   - use a `$project` stage after ``$score`` to project the
     ``scoreDetails`` field

   - use a `$addFields` stage after ``$score`` to add the
     ``scoreDetails`` field to your pipeline output

The ``scoreDetails`` field contains the following subfields:

> **Note:** 

   MongoDB does not guarantee any specific output format for
   ``scoreDetails``. 

For example, the following code blocks shows the ``scoreDetails`` field for a
``$score`` operation with an ``$add`` expression:

```js
{
 _id: ObjectId('55f5a192d4bede9ac365b257'),
 scoreDetails: {
   value: 0.5,
   description: 'the score calculated from multiplying a weight in the range [0,1] with either a normalized or nonnormalized value:',
   rawScore: 145,
   normalization: 'sigmoid',
   weight: 0.5,
   expression: '{ string: { $add: [ 'field', 'myField' ] } }',
   details: []
 }
```

  },
