====================================

# $mergeObjects (accumulator operator)

## Definition

.. group:: $mergeObjects

Returns a document created by combining the input documents
for each group.

The ``$mergeObjects`` accumulator is available in these stages:

- `$bucket`
- `$bucketAuto`
- `$group`

> **Note:** Other Uses of ``$mergeObjects``

   This page describes ``$mergeObjects`` when used as an
   **accumulator**. Accumulators return an aggregated value
   across a group of input documents.

   You can also use ``$mergeObjects`` in these other contexts:

   - `$mergeObjects (expression)`,
     which merges an array of documents into a single document.
   - :window:`$mergeObjects (window function) <$mergeObjects>`,
     which is used in the `$setWindowFields` stage to
     return a merged document from documents in a window.

## Syntax

```none
{ $mergeObjects: <expression> }
```

The ``<expression>`` can be any valid :ref:`expression
<aggregation-expressions>` that evaluates to a document.

## Behavior

``$mergeObjects`` ignores ``null`` input values. If all input
values are ``null``, ``$mergeObjects`` returns an empty document
``{ }``.

``$mergeObjects`` overwrites field values as it merges documents. If
multiple input documents contain the same field name, the output
contains the value from the *last* input document that contains the
conflicting field.

## Example

Create a ``movieReviews`` collection:

code-examples/tested/command-line/mongosh/aggregation/accumulators/mergeObjects/load-data.js
   :language: javascript
   :category: usage example

Each movie has two documents:

- One from filmCritic with ``rating`` and ``votes`` fields.
- One from viewerVault with ``tomatometer`` and ``audienceScore``
  fields.

Because the two source documents have different field names,
``$mergeObjects`` can combine them into a complete profile that includes
all four fields.

The following pipeline uses ``$mergeObjects`` in a
`$group` stage to combine the review data from each
source into a single document for each movie:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/mergeObjects/merge-ratings.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/mergeObjects/merge-ratings-output.sh
   :visible: false
   :language: javascript
```

In the preceding pipeline:

- `$group` groups documents by ``title`` and uses
  ``$mergeObjects`` to merge the ``data`` sub-documents from
  each source. Because the FilmCritic and ViewerVault documents
  contain different field names, the merged result includes
  all fields from both sources.
- `$sort` sorts the results alphabetically by title.
