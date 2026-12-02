==========================

# $map (expression operator)

## Definition

.. expression:: $map

   Applies an `expression` to
   each item in an array and returns an array with the applied results.

## Compatibility

.. |operator-method| replace:: ``$map``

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

The `$map` expression has the following syntax:

```javascript
{ 
   $map: {
      input: <expression>,
      as: <string>,
      arrayIndexAs: <string>,
      in: <expression>
   }
}
```

For more information on expressions, see
`aggregation-expressions`.

## Examples

### Add to Each Element of an Array

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The following aggregation operation uses `$map` with
the `$add` expression to add ``10`` to each element
in the ``location.geo.coordinates`` array:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/add-to-each-element.snippet.add-to-each-element.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/add-to-each-element-output.sh
   :language: javascript
```

### Truncate Each Array Element

The following aggregation operation uses `$map` to
`truncate` each element in the
``location.geo.coordinates`` array to its integer:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/truncate-each-element.snippet.truncate-each-element.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/truncate-each-element-output.sh
   :language: javascript
```

### Apply Arithmetic Operators to Each Array Element

The following aggregation operation uses the `$addFields`
stage to add a new ``genreScores`` field. The operation uses
`$map` to apply `$multiply` and
`$add` to each element in the ``genres`` array,
computing a score based on the character count of each genre name:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/arithmetic-operators.snippet.arithmetic-operators.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/arithmetic-operators-output.sh
   :language: javascript
```

.. _map-index-example:

### Access the Index of Each Item in an Array

The ``genres`` field in the ``movies`` collection contains an array
of genre names for each movie.

The following example uses ``arrayIndexAs``. The ``myIndex``
variable has the index of each genre in the ``genres`` array.
The example returns documents with these fields:

- Movie title.
- Genre name.
- Position of the genre in the ``genres`` array in the ``rank``
  field.
- ``isPrimary`` boolean that is ``true`` for the first genre in
  the array, and ``false`` for the other genres.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/array-index-as.snippet.array-index-as.js
   :language: javascript
   :category: usage example
   :emphasize-lines: 13, 16, 17

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/array-index-as-output.sh
   :language: javascript
```

.. _map-IDX-example:

### Use ``$$IDX`` to Access the Index

The :variable:`$$IDX <IDX>` variable returns the index of the current
element in the ``input`` array. You can use ``$$IDX`` if you omit the
``arrayIndexAs`` field from the expression.

The following example returns the same documents as the previous
example in `map-index-example`, but uses ``$$IDX`` instead of
``arrayIndexAs``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/idx-variable.snippet.idx-variable.js
   :language: javascript
   :category: usage example
   :emphasize-lines: 15, 16

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/map/idx-variable-output.sh
   :language: javascript
```

## Learn More

To learn more about expressions used in the previous examples, see:

- `$add`
- `$multiply`
- `$trunc`
- `$strLenCP`
