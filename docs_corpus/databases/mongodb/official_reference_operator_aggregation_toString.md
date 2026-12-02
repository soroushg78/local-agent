================================

# $toString  (expression operator)

## Definition

.. expression:: $toString

   Converts a value to a string. If the value cannot be converted
   to a string, `$toString` errors. If the value is null or
   missing, `$toString` returns null.

   `$toString` has the following syntax:

   .. code-block:: javascript

      {
         $toString: <expression>
      }

   The `$toString` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toString` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "string" } }

   .. seealso::

      - `$convert`
      - `$dateToString`

## Behavior

The following table lists the input types that can be converted to a
string:

.. seealso::

   To convert strings in bases other than ``10``, use
   `$convert` with the ``base`` option.

The following table lists some conversion to string examples:

## Example

Create a collection ``orders`` with the following documents:

```javascript
db.orders.insertMany( [
   { _id: 1, item: "apple",  qty: 5, zipcode: 93445 },
   { _id: 2, item: "almonds", qty: 2, zipcode: "12345-0030" },
   { _id: 3, item: "peaches",  qty: 5, zipcode: 12345 },
] )
```

The following aggregation operation on the ``orders`` collection
converts the ``zipcode`` to string before sorting by the string value:

```javascript
// Define stage to add convertedZipCode field with the converted zipcode value

zipConversionStage = {
   $addFields: {
      convertedZipCode: { $toString: "$zipcode" }
   }
};

// Define stage to sort documents by the converted zipcode

sortStage = {
   $sort: { "convertedZipCode": 1 }
};

db.orders.aggregate( [
  zipConversionStage,
  sortStage
] )
```

The operation returns the following documents:

```javascript
{
  _id: 3,
  item: 'peaches',
  qty: 5,
  zipcode: 12345,
  convertedZipCode: '12345'
},
{
  _id: 2,
  item: 'almonds',
  qty: 2,
  zipcode: '12345-0030',
  convertedZipCode: '12345-0030'
},
{
  _id: 1,
  item: 'apple',
  qty: 5,
  zipcode: 93445,
  convertedZipCode: '93445'
}
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
