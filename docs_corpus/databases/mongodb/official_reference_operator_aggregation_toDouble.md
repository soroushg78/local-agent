===============================

# $toDouble (expression operator)

## Definition

.. expression:: $toDouble

   Converts a value to a double. If the value cannot be converted to
   an double, `$toDouble` errors. If the value is null or
   missing, `$toDouble` returns null.

   `$toDouble` has the following syntax:

   .. code-block:: javascript

      {
         $toDouble: <expression>
      }

   The `$toDouble` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toDouble` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "double" } }

## Behavior

The following table lists the input types that can be converted to a
double:

.. seealso::

   To convert strings in bases other than ``10``, use
   `$convert` with the ``base`` option.

The following table lists some conversion to double examples:

.. _subnormal-numbers-parse-behavior-toDouble:

### Subnormal Numbers

Starting in MongoDB 8.3, the server is able to parse the full range of all 
representable double precision floating point numbers. This includes *subnormal 
numbers* where the most significant digit has leading zeroes and the exponent 
has the least possible value. For details, see `Subnormal Number 
<https://en.wikipedia.org/wiki/Subnormal_number>`_.

In earlier versions of MongoDB, the server returns an error when you try to 
parse these numbers. The following example raises an error in versions earlier 
than MongoDB 8.3:

```javascript
db.t.insertOne( { v: "7.08263e-317" } )

db.t.aggregate([
  {
    $project: {
      converted: {
        $convert: { input: "$v", to: "double" },
      }
    }
   }
])
```

This example fails with an error similar to the following:

```none
MongoServerError[ConversionFailure]: Executor error during aggregate command on namespace: test.t :: 
caused by :: Failed to parse number '7.08263e-317' in $convert with no onError value: Out of range
```

## Example

Create a collection ``weather`` with the following documents:

```javascript
db.weather.insertMany( [
   { _id: 1, date: new Date("2018-06-01"), temp: "26.1C" },
   { _id: 2,  date: new Date("2018-06-02"), temp: "25.1C" },
   { _id: 3,  date: new Date("2018-06-03"), temp: "25.4C" },
] )
```

The following aggregation operation on the ``weather`` collection
parses the ``temp`` value and converts to a double:

```javascript
// Define stage to add degrees field with converted value

tempConversionStage = { 
   $addFields: { 
      degrees: { $toDouble: { $substrBytes: [ "$temp", 0, 4 ] } } 
   }
};

db.weather.aggregate( [
   tempConversionStage,
] )
```

The operation returns the following documents:

```javascript
{ "_id" : 1, "date" : ISODate("2018-06-01T00:00:00Z"), "temp" : "26.1C", "degrees" : 26.1 }
{ "_id" : 2, "date" : ISODate("2018-06-02T00:00:00Z"), "temp" : "25.1C", "degrees" : 25.1 }
{ "_id" : 3, "date" : ISODate("2018-06-03T00:00:00Z"), "temp" : "25.4C", "degrees" : 25.4 }
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
