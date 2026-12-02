.. _agg-expr-isArray:

# $isArray (expression operator)

## Definition

.. expression:: $isArray

   Determines if the operand is an array. Returns a boolean.

   `$isArray` has the following syntax:

   .. code-block:: javascript

      { $isArray: [ <expression> ] }

## Behavior

The ``<expression>`` can be any valid :ref:`expression
<aggregation-expressions>`. For more information on expressions, see
`aggregation-expressions`.

> **Note:** 

   .. include:: /includes/aggregation/fact-arrays-in-arguments.rst

## Example

Create a collection named ``warehouses`` with the following documents:

```javascript
db.warehouses.insertMany( [
   { _id : 1, instock: [ "chocolate" ], ordered: [ "butter", "apples" ] },
   { _id : 2, instock: [ "apples", "pudding", "pie" ] },
   { _id : 3, instock: [ "pears", "pecans" ], ordered: [ "cherries" ] },
   { _id : 4, instock: [ "ice cream" ], ordered: [ ] }
] )
```

Check if the ``instock`` and the ``ordered`` fields are arrays. If both
fields are arrays, concatenate them:

```javascript
db.warehouses.aggregate( [
   { $project:
      { items: 
          { $cond:
            {
              if: { $and: [ { $isArray: "$instock" },
                            { $isArray: "$ordered" } 
                          ] },
              then: { $concatArrays: [ "$instock", "$ordered" ] },
              else: "One or more fields is not an array."
            }
          }
      }
   }
] )
```

```javascript
{ _id : 1, items : [ "chocolate", "butter", "apples" ] }
{ _id : 2, items : "One or more fields is not an array." }
{ _id : 3, items : [ "pears", "pecans", "cherries" ] }
{ _id : 4, items : [ "ice cream" ] }
```

.. seealso::

   - `$cond`
   - `$concatArrays`
