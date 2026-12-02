================================

# $toDecimal (expression operator)

## Definition

.. expression:: $toDecimal

   Converts a value to a decimal. If the value cannot be converted
   to a decimal, `$toDecimal` errors. If the value is null or
   missing, `$toDecimal` returns null.

   `$toDecimal` has the following syntax:

   .. code-block:: javascript

      {
         $toDecimal: <expression>
      }

   The `$toDecimal` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toDecimal` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "decimal" } }

   .. seealso::

      `$convert`

## Behavior

The following table lists the input types that can be converted to a
decimal:

   * - Double
     - Returns double value as a decimal.

   * - Decimal
     - No-op. Returns the decimal.

   * - Integer

     - Returns the int value as a decimal.

   * - Long

     - Returns the long value as a decimal.

   * - String
     - Returns the numerical value of the string as a decimal.

       The string value must be of a base\ :sub:`10` numeric value (e.g.
       ``"-5.5"``, ``"123456"``).

       You cannot convert a string value of a non-base\ :sub:`10`
       number (e.g. ``"0x6400"``)

   * - Date

     - Returns the number of milliseconds since the epoch that
       corresponds to the date value.

.. seealso::

   To convert strings in bases other than ``10``, use
   `$convert` with the ``base`` option.

The following table lists some conversion to decimal examples:

## Example

Create a collection ``orders`` with the following documents:

```javascript
db.orders.insertMany( [
   { _id: 1, item: "apple", qty: 5, price: 10 },
   { _id: 2, item: "pie", qty: 10, price: Decimal128("20.0") },
   { _id: 3, item: "ice cream", qty: 2, price: "4.99" },
   { _id: 4, item: "almonds",  qty: 5, price: 5 }
] )
```

The following aggregation operation on the ``orders`` collection
converts the ``price`` to a decimal and the ``qty`` to an integer
before calculating the total price:

```javascript
// Define stage to add convertedPrice and convertedQty fields with the converted price and qty values

priceQtyConversionStage = { 
   $addFields: { 
      convertedPrice: { $toDecimal: "$price" },
      convertedQty: { $toInt: "$qty" },
   }
};

// Define stage to calculate total price by multiplying convertedPrice and convertedQty fields 

totalPriceCalculationStage = { 
   $project: { item: 1, totalPrice: { $multiply: [ "$convertedPrice", "$convertedQty" ] } }
};

db.orders.aggregate( [
   priceQtyConversionStage,
   totalPriceCalculationStage
] )
```

The operation returns the following documents:

  { _id: 1, item: 'apple', totalPrice: Decimal128("50") },
  { _id: 2, item: 'pie', totalPrice: Decimal128("200.0") },
  { _id: 3, item: 'ice cream', totalPrice: Decimal128("9.98") },
  { _id: 4, item: 'almonds', totalPrice: Decimal128("25") }

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
