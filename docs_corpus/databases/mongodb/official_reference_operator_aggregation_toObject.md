================================

# $toObject (expression operator)

## Definition

.. expression:: $toObject

   Converts a string to an object. If the value cannot be converted,
   ``$toObject`` errors. If the value is ``null`` or missing, ``$toObject``
   returns null.

   ``$toObject`` has the following syntax:

   .. code-block:: javascript

      {
         $toObject: <expression>
      }

   ``$toObject`` takes any valid :ref:`expression
   <aggregation-expressions>`.

   ``$toObject`` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "object" } }

## Behavior

### Input Type Expectations

The following table describes the behavior of ``$toObject`` for
different input types:

### Parsing Rules

When converting a string to an object, ``$toObject``:

- Requires valid :term:`JSON` syntax. Comments and trailing commas are
  not allowed.

- Requires the top-level value to be an object. If the string
  does not represent an object, ``$toObject`` errors.

- Does not interpret Extended JSON type wrappers such as ``$oid``,
  ``$date``, or ``Timestamp(...)``. These remain strings or nested
  objects in the result.

- Preserves the last value when the object contains duplicate field
  names. Earlier values for the same field are discarded.

### Numeric Type Mapping

``$toObject`` converts numeric types based on their value and format:

- Integers within the 32-bit signed range become ``int``.

- Integers outside the 32-bit range but within the 64-bit signed range
  become ``long``.

- Integers outside the 64-bit signed range become ``double``, which can
  result in loss of precision.

- Numbers with a decimal point or exponent notation become ``double``.

## Examples

The following table shows examples of using ``$toObject`` to convert
strings to objects:

### Convert String to Object

Create a collection with strings stored in a field:

```javascript
db.jsonStrings.insertOne({
  _id: 1,
  config: '{"feature": true, "threshold": 10}'
})
```

The following aggregation converts the string in ``config`` to an
object:

```javascript
db.jsonStrings.aggregate([
  {
    $project: {
      _id: 0,
      parsedConfig: { $toObject: "$config" }
    }
  }
])
```

This operation returns a document where ``parsedConfig`` is a nested
document with a boolean and an integer value:

```javascript
{ parsedConfig: { feature: true, threshold: 10 } }
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
