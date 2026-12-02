==========================

# $pow (expression operator)

.. Substitution used in includes and in the body of this text
.. |operatorName| replace:: ``$pow``

## Definition

.. expression:: $pow 

   Raises a number to the specified exponent and returns the result.
   `$pow` has the following syntax:

   .. code-block:: javascript

      { $pow: [ <number>, <exponent> ] }

   The ``<number>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a number.

   The ``<exponent>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a number.

   You cannot raise ``0`` to a negative exponent.

## Behavior

When input types are mixed, |operatorName| promotes the smaller input 
type to the larger of the two. A type is considered larger when it 
represents a wider range of values. The order of numeric types from 
smallest to largest is: integer → long → double → decimal

The larger of the input types also determines the result type unless 
the operation overflows and is beyond the range represented by that 
larger data type. In cases of overflow, |operatorName| promotes the 
result according to the following order:

- If the larger input type is :bsontype:`integer <Int32>`, the result type 
  is promoted to :bsontype:`long <Int64>`.

- If the larger input type is :bsontype:`long <Int64>`, the result type is 
  promoted to :bsontype:`double <Double>`.

- If the larger type is :bsontype:`double <Double>` or 
  :bsontype:`decimal <Decimal128>`, the overflow result is represented 
  as + or - infinity. There is no type promotion of the result.

## Example

Create a collection called ``quizzes`` with the following documents:

```javascript
db.quizzes.insertMany( [
   { 
      _id : 1, 
      scores : [
         { name : "dave123", score : 85 },
         { name : "dave2", score : 90 },
         { name : "ahn", score : 71 }
      ]
   },
   {
      _id : 2,
      scores : [
         { name : "li", quiz : 2, score : 96 },
         { name : "annT", score : 77 },
         { name : "ty", score : 82 }
      ]
   }
] )
```

The following example calculates the variance for each quiz:

```javascript
db.quizzes.aggregate( [
   { $project: { variance: { $pow: [ { $stdDevPop: "$scores.score" }, 2 ] } } }
] )
```

The operation returns the following results:

```javascript
{ _id : 1, variance : 64.66666666666667 }
{ _id : 2, variance : 64.66666666666667 }
```
