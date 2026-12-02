===========================

# $sqrt (expression operator)

## Definition

.. expression:: $sqrt

   Calculates the square root of a positive number and returns the
   result as a double.

   `$sqrt` has the following syntax:

   .. code-block:: javascript

      { $sqrt: <number> }

   The argument can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a *non-negative*
   number. For more information
   on expressions, see `aggregation-expressions`.

## Behavior

The default return type is a :bsontype:`double <Double>`. If at least 
one operand is a :bsontype:`decimal <Decimal128>`, then the return 
type is a decimal.

`$sqrt` errors on negative numbers.

## Example

A collection ``points`` contains the following documents:

```javascript
db.points.insertMany( [ 
   { _id: 1, p1: { x: 5, y: 8 }, p2: { x: 0, y: 5} },
   { _id: 2, p1: { x: -2, y: 1 }, p2: { x: 1, y: 5} },
   { _id: 3, p1: { x: 4, y: 4 }, p2: { x: 4, y: 0} }
] )
```

The following example uses `$sqrt` to calculate the
distance between ``p1`` and ``p2``:

```javascript
db.points.aggregate([
   {
     $project: {
        distance: {
           $sqrt: { 
               $add: [
                  { $pow: [ { $subtract: [ "$p2.y", "$p1.y" ] }, 2 ] },
                  { $pow: [ { $subtract: [ "$p2.x", "$p1.x" ] }, 2 ] }
               ]
           }
        }
     }
   }
])
```

The operation returns the following results:

```javascript
{ _id: 1, distance: 5.830951894845301 }
{ _id: 2, distance: 5 }
{ _id: 3, distance: 4 }
```
