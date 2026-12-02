================================

# $setUnion (accumulator operator)

## Definition

.. group:: $setUnion

Returns an array of the unique elements in the array values across a
group of documents.

.. versionadded:: 8.1

The ``$setUnion`` accumulator is available in these stages:

- `$bucket`
- `$bucketAuto`
- `$group`

> **Note:** Other Uses of ``$setUnion``

   This page describes ``$setUnion`` when used as an **accumulator**.
   Accumulators return a single aggregated value across a group of
   input documents.

   You can also use ``$setUnion`` in these other contexts:

   - `$setUnion (expression)`, which combines
     two or more arrays into a single array of unique elements.

   - :window:`$setUnion (window function) <$setUnion>`, which is used
     in the `$setWindowFields` stage to return a single array
     of the unique elements in the array values in a window.

.. _setUnion-syntax:

## Syntax

```javascript
{ $setUnion: "<array field>" }
```

.. _setUnion-behavior:

## Behavior

.. |set-operator-name| replace:: ``$setUnion``

.. including files define |set-operator-name|

|set-operator-name| performs set operation on arrays, treating arrays
as sets. If an array contains duplicate entries, |set-operator-name|
ignores the duplicate entries. |set-operator-name| ignores the order of
the elements.

.. set-output

|set-operator-name| filters out duplicates in its result to output an
array that contains only unique entries. The order of the elements in
the output array is unspecified.

If a set contains a nested array element, ``$setUnion`` does not descend
into the nested array but evaluates the array at top-level.

To see how ``$setUnion`` treats nested array elements, see the
examples in the `$setUnion (expression)`
section.

Arguments that are ``null`` or evaluate to ``null`` are included in the
results. Arguments that refer to a field that is missing are not 
included in the results.

## Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

This example uses ``$setUnion`` to return the distinct genres that three
specific directors have worked in:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/setUnion/setUnion-group-example.snippet.group-example.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/setUnion/setUnion-group-example-output.sh
   :visible: false
   :language: javascript
```

The preceding pipeline:

- Uses `$unwind` to create a separate document for each
  director credit.

- Uses `$match` to filter for three specific directors.

- Uses `$group` to group by director, count the movies with
  :group:`$sum`, and combine the ``genres`` arrays of all of the
  director's movies into a single array of unique genres with
  ``$setUnion``.

- Uses `$sort` to sort results by director name.

## Limitations

- ``$setUnion`` only supports arrays and expressions that resolve to an
  array.

## Learn More

- `accumulators-ref`
- :group:`$concatArrays`
- `$group`
