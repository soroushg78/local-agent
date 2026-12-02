=========================

# $ln (expression operator)

## Definition

.. expression:: $ln 

   Calculates the natural logarithm *ln* (i.e log\ :sub:`e`) of a number and
   returns the result as a double.

   `$ln` has the following syntax:

   .. code-block:: javascript

      { $ln: <number> }

   The ``<number>`` expression can be any valid :ref:`expression
   <aggregation-expressions>` as long as it resolves to a non-negative
   number. For more information on expressions, see
   `aggregation-expressions`.

   `$ln` is equivalent to ``$log: [ <number>, Math.E ]``
   expression, where ``Math.E`` is a JavaScript representation for
   Euler's number *e*.

## Behavior

The default return type is a :bsontype:`double <Double>`. If at least 
one operand is a :bsontype:`decimal <Decimal128>`, then the return 
type is a decimal.

## Example

A collection ``sales`` contains the following documents:

```javascript
db.sales.insertMany( [
   { _id: 1, year: "2000", sales: 8700000 },
   { _id: 2, year: "2005", sales: 5000000 },
   { _id: 3, year: "2010", sales: 6250000 }
] )
```

The following example transforms the ``sales`` data:

```javascript
db.sales.aggregate( [ { $project: { x: "$year", y: { $ln: "$sales"  } } } ] )
```

The operation returns the following results:

```javascript
{ "_id" : 1, "x" : "2000", "y" : 15.978833583624812 }
{ "_id" : 2, "x" : "2005", "y" : 15.424948470398375 }
{ "_id" : 3, "x" : "2010", "y" : 15.648092021712584 }
```

.. seealso::

   `$log`
