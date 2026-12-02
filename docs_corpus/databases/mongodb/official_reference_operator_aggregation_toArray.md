==============================

# $toArray (expression operator)

## Definition

.. expression:: $toArray

   Converts a value to an array. If the value cannot be converted,
   ``$toArray`` errors. If the value is ``null`` or missing, ``$toArray``
   returns null.

   ``$toArray`` has the following syntax:

   .. code-block:: javascript

      {
         $toArray: <expression>
      }

   ``$toArray`` takes any valid :ref:`expression
   <aggregation-expressions>`.

   ``$toArray`` is a shorthand for the following `$convert`
   expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "array" } }

## Behavior

### Input Type Expectations

The following table describes the behavior of ``$toArray`` for
different input types:

### Parsing Rules

When converting a string to an array, ``$toArray``:

- Requires valid :term:`JSON` syntax. Comments and trailing commas are
  not allowed.

- Requires the top-level value to be an array. If the string
  does not represent an array, ``$toArray`` errors.

- Does not interpret Extended JSON type wrappers such as ``$oid``,
  ``$date``, or ``Timestamp(...)``. These remain strings or nested
  objects in the result.

### binData Conversion

When converting binData to an array, ``$toArray``:

- Accepts binData with subtype 9 values.

- Converts ``PACKED_BIT`` vectors to ``boolean`` arrays.

- Converts ``INT8`` vectors to ``integer`` arrays.

- Converts ``FLOAT32`` vectors to ``double`` arrays.

### Numeric Type Mapping

``$toArray`` converts numeric types based on their value and format:

- Integers within the 32-bit signed range become ``int``.

- Integers outside the 32-bit range but within the 64-bit signed range
  become ``long``.

- Integers outside the 64-bit signed range become ``double``, which can
  result in loss of precision.

- Numbers with a decimal point or exponent notation become ``double``.

## Examples

The following table shows examples of using ``$toArray`` to convert
strings to arrays:

### Convert String to Array

Insert a document into the ``jsonStrings`` collection:

```javascript
db.jsonStrings.insertOne({_id: 1})
```

The following operation converts strings to arrays:

```javascript
db.jsonStrings.aggregate([
  {
    $project: {
      _id: 0,
      numbers: { $toArray: "[1, 2, 3]" },
      documents: { $toArray: '[{"a": 1}, {"b": 2}]' }
    }
  }
])
```

The ``numbers`` field in the result is an array of integers, and
``documents`` is an array of embedded documents:

```json
{
  numbers: [ 1, 2, 3 ],
  documents: [ { a: 1 }, { b: 2 } ]
}
```

### Convert binData to Array

The following operation converts binData vectors to arrays:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/bindata-to-array/variants/load-data.snippet.insert-bindata-variants.js
   :language: javascript
   :category: usage example

```javascript
db.t.aggregate([
  {
    $project: {
      _id: 0,
      original: "$v",
      asArray: { $toArray: "$v" }
    }
  }
])
```

The operation returns:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/bindata-to-array/variants/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
