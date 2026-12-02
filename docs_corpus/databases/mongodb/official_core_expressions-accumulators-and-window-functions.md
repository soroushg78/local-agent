.. _mql-operator-contexts:

# Expressions, Accumulators, and Window Functions

Some aggregation operators, such as ``$avg``, ``$sum``, and ``$max``,
appear in more than one context, and each context gives the operator
different behavior. For example:

- As an expression, ``$avg`` returns the average of the
  elements in an array.

- As an accumulator, ``$avg`` returns the average of
  values across a group of documents.

- As a window function, ``$avg`` returns the average of values from the
  documents in a window.

The stage that contains an operator determines its behavior. The same
operator name can accept different arguments and return different
results depending on where you use it. This page describes the three
contexts and how to disambiguate them.

The following diagram conceptualizes how expressions, accumulators, and
window functions execute:

The following table summarizes how the three operator types differ.

## Expressions

An expression resolves to a value for a single input document.
Expressions do not mutate their inputs.

Expression operators accept an array of arguments and have the
following generic form:

```javascript
{ <operator>: [ <argument1>, <argument2> ... ] }
```

If an operator accepts a single argument, you can omit the outer
array.

Expressions also provide the arguments for accumulators and window
functions. For example, in ``{ $sum: "$price" }``, the field path
``"$price"`` is an expression.

To learn more, see `expressions-ref-landing`.

## Accumulators

An accumulator calculates a single aggregated value, such as a sum,
maximum, or minimum, across a variable number of input documents. In
practical implementations, accumulators maintain state between the
documents that they process while executing a grouping operation.

The number of output documents returned by a `$group` stage is
equal to the number of groups. For each of these groups, an accumulator
calculates an aggregate value across the group.

You can use accumulators in the aggregation pipeline stages that perform
grouping operations:

- `$bucket`

- `$bucketAuto`

- `$group`

To learn more, see `accumulators-ref`.

## Window Functions

A window function returns a value that is based on a window, which is a
span of documents defined relative to the current document. You define
the window with the ``partitionBy``, ``sortBy``, and ``window`` fields
of the `$setWindowFields` stage.

For operators that work as both accumulators and window functions, the
difference is what the operator aggregates over and how many values it
returns:

- As an accumulator, the operator aggregates over a group of documents
  and returns a single value for the group.

- As a window function, the operator aggregates over a window of
  documents and returns a value for each document.

You can use window functions only in the `$setWindowFields`
stage. `$setWindowFields` also supports operators that are
specific to windows, such as ``$rank`` and ``$shift``.

To learn more, see `window-functions-ref`.

## Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The following examples use ``$sum`` in all three contexts. Each one
returns a different result, which shows how the context determines an
operator's behavior.

### Expression Example

The following example uses ``$sum`` as an expression to add two fields
within each document. The pipeline returns one total for each document
that it matches.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/sum/sum-expression-example.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/sum/sum-expression-example-output.sh
   :visible: false
   :language: javascript
```

### Accumulator Example

The following example uses ``$sum`` as an accumulator to total one field
across every document in each group. The pipeline returns one total for
each content rating instead of one total for each document.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/sum/sum-group-example.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/sum/sum-group-example-output.sh
   :visible: false
   :language: javascript
```

### Window Function Example

The following example uses ``$sum`` as a window function to total one
field across a window of documents. The pipeline returns a running total
for each document, and that total depends on the document's window.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/window-functions/sum/sum-window-example.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/window-functions/sum/sum-window-example-output.sh
   :visible: false
   :language: javascript
```

## Learn More

- `expressions-ref-landing`

- `accumulators-ref`

- `window-functions-ref`
