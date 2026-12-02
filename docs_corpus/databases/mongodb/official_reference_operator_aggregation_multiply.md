===============================

# $multiply (expression operator)

.. Substitution used in includes and in the body of this text
.. |operatorName| replace:: ``$multiply``

## Definition

.. expression:: $multiply

   Multiplies numbers together and returns the result. Pass the
   arguments to `$multiply` in an array.

   The `$multiply` expression has the following syntax:

   .. code-block:: javascript

      { $multiply: [ <expression1>, <expression2>, ... ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>` as long as they resolve to numbers. For
   more information on expressions, see `aggregation-expressions`.

   Starting in MongoDB 6.1 you can optimize the ``$multiply`` operation.
   To improve performance, group references at the end of the argument
   list. For example,

   .. code-block:: javascript

      $multiply: [ 1, 2, 3, '$a', '$b', '$c' ]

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

Consider a ``sales`` collection with the following documents:

```javascript
db.sales.insertMany( [
   { _id : 1, "item" : "abc", "price" : 10, "quantity": 2, date: ISODate("2014-03-01T08:00:00Z") },
   { _id : 2, "item" : "jkl", "price" : 20, "quantity": 1, date: ISODate("2014-03-01T09:00:00Z") },
   { _id : 3, "item" : "xyz", "price" : 5, "quantity": 10, date: ISODate("2014-03-15T09:00:00Z") }
] )
```

The following aggregation uses the `$multiply` expression
in the `$project` pipeline to multiply the ``price`` and the
``quantity`` fields:

```javascript
db.sales.aggregate(
   [
     { $project: { date: 1, item: 1, total: { $multiply: [ "$price", "$quantity" ] } } }
   ]
)
```

The operation returns the following results:

```javascript
{ "_id" : 1, "item" : "abc", "date" : ISODate("2014-03-01T08:00:00Z"), "total" : 20 }
{ "_id" : 2, "item" : "jkl", "date" : ISODate("2014-03-01T09:00:00Z"), "total" : 20 }
{ "_id" : 3, "item" : "xyz", "date" : ISODate("2014-03-15T09:00:00Z"), "total" : 50 }
```
