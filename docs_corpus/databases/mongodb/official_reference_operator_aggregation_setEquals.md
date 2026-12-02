=================================

# $setEquals  (expression operator)

## Definition

.. expression:: $setEquals

   Compares two or more arrays and returns ``true`` if they have the
   same distinct elements and ``false`` otherwise.

   `$setEquals` has the following syntax:

   .. code-block:: javascript

      { $setEquals: [ <expression1>, <expression2>, ... ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>` as long as they each resolve to an array.
   For more information on expressions, see
   `aggregation-expressions`.

## Behavior

.. |set-operator-name| replace:: `$setEquals`

.. including files define |set-operator-name|

|set-operator-name| performs set operation on arrays, treating arrays
as sets. If an array contains duplicate entries, |set-operator-name|
ignores the duplicate entries. |set-operator-name| ignores the order of
the elements.

.. set-output

|set-operator-name| filters out duplicates in its result to output an
array that contains only unique entries. The order of the elements in
the output array is unspecified.

   :end-before: set-output

## Example

Consider a ``bakeryOrders`` collection with the following documents:

```javascript
db.bakeryOrders.insertMany( [
    { _id: 0, cakes: ["chocolate", "vanilla"], cupcakes: ["chocolate", "vanilla"] },
    { _id: 1, cakes: ["chocolate", "vanilla"], cupcakes: ["vanilla", "chocolate"] },
    { _id: 2, cakes: ["chocolate", "chocolate"], cupcakes: ["chocolate"] },
    { _id: 3, cakes: ["vanilla"], cupcakes: ["chocolate"] },
    { _id: 4, cakes: ["vanilla"], cupcakes: [] }
 ] )
```

The following operation uses the `$setEquals` operator to
determine if the ``cakes`` array and the ``cupcakes`` array in each order
contain the same flavors:

```javascript
db.bakeryOrders.aggregate(
   [
      { 
         $project: { 
            _id: 0, 
            cakes: 1, 
            cupcakes: 1, 
            sameFlavors: { $setEquals: [ "$cakes", "$cupcakes" ] } 
         } 
      }
   ] )
```

> **Note:** $project

   The `$project` stage specifies which fields are included
   in the output documents. In this example, the `$project` 
   stage:

   - Excludes the ``_id`` field from the output.
   - Includes the ``cakes`` and ``cupcakes`` fields in the output.
   - Outputs the result of the ``$setEquals`` operator in a new field 
     called ``sameFlavors``.

The operation returns the following results:

```javascript
{
 cakes: [ "chocolate", "vanilla" ],
 cupcakes: [ "chocolate", "vanilla" ],
 sameFlavors: true
},
{
 cakes: [ "chocolate", "vanilla" ],
 cupcakes: [ "vanilla", "chocolate" ],
 sameFlavors: true
},
{ 
 cakes: [ "chocolate", "chocolate" ],
 cupcakes: [ "chocolate" ],
 sameFlavors: true
},
{
 cakes: [ "vanilla" ],
 cupcakes: [ "chocolate" ],
 sameFlavors: false
},
{ 
   cakes: [ "vanilla" ], 
   cupcakes: [], 
   sameFlavors: false 
}
```
