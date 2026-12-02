===========================

# $ceil (expression operator)

## Definition

.. expression:: $ceil

   Returns the smallest integer greater than or equal to the specified
   number.

   `$ceil` has the following syntax:

   .. code-block:: javascript

      { $ceil: <number> }

   The ``<number>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a number. For
   more information on expressions, see `aggregation-expressions`.

## Behavior

## Example

Create a collection named ``samples`` with the following documents:

```javascript
db.samples.insertMany(
   [
      { _id: 1, value: 9.25 },
      { _id: 2, value: 8.73 },
      { _id: 3, value: 4.32 },
      { _id: 4, value: -5.34 }
   ]
)
```

The following example returns both the original value and the ceiling
value:

```javascript
db.samples.aggregate([
   { $project: { value: 1, ceilingValue: { $ceil: "$value" } } }
])
```

The operation returns the following results:

```javascript
{ "_id" : 1, "value" : 9.25, "ceilingValue" : 10 }
{ "_id" : 2, "value" : 8.73, "ceilingValue" : 9 }
{ "_id" : 3, "value" : 4.32, "ceilingValue" : 5 }
{ "_id" : 4, "value" : -5.34, "ceilingValue" : -5 }
```
