==========================

# $log (expression operator)

## Definition

.. expression:: $log 

   Calculates the log of a number in the specified base and returns the
   result as a double.

   `$log` has the following syntax:

   .. code-block:: javascript

      { $log: [ <number>, <base> ] }
   
   The ``<number>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a non-negative number.

   The ``<base>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a positive
   number greater than ``1``.

   For more information on expressions, see `aggregation-expressions`.

## Behavior

The default return type is a :bsontype:`double <Double>`. If at least 
one operand is a :bsontype:`decimal <Decimal128>`, then the return 
type is a decimal.

## Example

A collection ``integers`` contains the following documents:

```javascript
db.integers.insertMany( [
   { _id: 1, int: 5 },
   { _id: 2, int: 2 },
   { _id: 3, int: 23 },
   { _id: 4, int: 10 }
] )
```

The following example uses log\ :sub:`2` in its calculation to
determine the number of bits required to represent the value of
``int``.

```javascript
db.integers.aggregate([
   { $project: { bitsNeeded:
      {
         $floor: { $add: [ 1, { $log: [ "$int", 2 ] } ] } } }
      }
])
```

The operation returns the following results:

```javascript
{ "_id" : 1, "bitsNeeded" : 3 }
{ "_id" : 2, "bitsNeeded" : 2 }
{ "_id" : 3, "bitsNeeded" : 5 }
{ "_id" : 4, "bitsNeeded" : 4 }
```

.. seealso::

   - `$log10`
   - `$ln`
