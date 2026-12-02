==============================

# $toLong  (expression operator)

## Definition

.. expression:: $toLong

   Converts a value to a long. If the value cannot be converted
   to a long, `$toLong` errors. If the value is null or
   missing, `$toLong` returns null.

   `$toLong` has the following syntax:

   .. code-block:: javascript

      {
         $toLong: <expression>
      }

   The `$toLong` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toLong` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "long" } }

   .. seealso::

      `$convert`

## Behavior

The following table lists the input types that can be converted to a
long:

   * - Double
     - Returns truncated value.

       The truncated double value must fall within the minimum and
       maximum value for a long.

       You cannot convert a double value whose truncated value is less
       than the minimum long value or is greater than the maximum
       long value.

   * - Decimal
     - Returns truncated value.

       The truncated decimal value must fall within the minimum and
       maximum value for a long.

       You cannot convert a decimal value whose truncated value is less
       than the minimum long value or is greater than the maximum
       long value.

   * - Integer

     - Returns the int value as a long.

   * - Long

     - No-op. Returns the long value.

   * - String
     - Returns the numerical value of the string.

       The string value must be of a base\ :sub:`10` long (e.g.
       ``"-5"``, ``"123456"``).

       You cannot convert a string value of a float or decimal or
       non-base\ :sub:`10` number (e.g. ``"-5.0"``, ``"0x6400"``)

   * - Date

     - Converts the Date into the number of milliseconds since the
       epoch.

.. seealso::

   To convert strings in bases other than ``10``, use
   `$convert` with the ``base`` option.

The following table lists some conversion to long examples:

## Example

Create a collection ``orders`` with the following documents:

```javascript
db.orders.insertMany( [
   { _id: 1, item: "apple", qty: Int32(5) },
   { _id: 2, item: "pie", qty: "100" },
   { _id: 3, item: "ice cream", qty: Long("500") },
   { _id: 4, item: "almonds", qty: "50" },
] )
```

The following aggregation operation on the ``orders`` collection
converts the ``qty`` to long before sorting by the value:

```javascript
// Define stage to add convertedQty field with converted qty value

qtyConversionStage = { 
   $addFields: { 
      convertedQty: { $toLong: "$qty" }
   }
};

// Define stage to sort documents by the converted qty values

sortStage = {
   $sort: { "convertedQty": -1 }
};

db.orders.aggregate( [
   qtyConversionStage,
   sortStage
])
```

The operation returns the following documents:

```javascript
{ _id: 3, item: 'ice cream', qty: Long("500"), convertedQty: Long("500") },
{ _id: 2, item: 'pie', qty: '100', convertedQty: Long("100") },
{ _id: 4, item: 'almonds', qty: '50', convertedQty: Long("50") },
{ _id: 1, item: 'apple', qty: 5, convertedQty: Long("5") }
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
