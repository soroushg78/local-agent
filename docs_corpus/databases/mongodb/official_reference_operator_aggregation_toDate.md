=============================

# $toDate (expression operator)

   

## Definition

.. expression:: $toDate

   Converts a value to a date. If the value cannot be converted
   to a date, `$toDate` errors. If the value is null or
   missing, `$toDate` returns null.

   `$toDate` has the following syntax:

   .. code-block:: javascript

      {
         $toDate: <expression>
      }

   The `$toDate` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toDate` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "date" } }

   .. seealso::

      - `$convert`
      - `$dateFromString`

## Behavior

The following table lists the input types that can be converted to a
date:

The following table lists some conversion to date examples:

  

## Example

Create a collection ``orders`` with the following documents:

```javascript
db.orders.insertMany( [
   { _id: 1, item: "apple", qty: 5, price: 2, order_date: new Date( "2018-03-20" ) },
   { _id: 2, item: "pie", qty: 10, price: 3, order_date: new Date( "2018-03-22" ) },
   { _id: 3, item: "ice cream", qty: 2, price: 4, order_date: "2018-03-15" },
   { _id: 4, item: "almonds" , qty: 5, price: 7, order_date: "2018-03-15 +10:00" }
] )
```

The following aggregation operation on the ``orders`` collection
converts the ``order_date`` to date before sorting by the date value:

```javascript
// Define stage to add convertedDate field with the converted order_date value

dateConversionStage = { 
   $addFields: { 
      convertedDate: { $toDate: "$order_date" }
   }
};

// Define stage to sort documents by the converted date

sortStage = {
   $sort: { "convertedDate": 1 }
};

db.orders.aggregate( [
   dateConversionStage,
   sortStage
] )
```

The operation returns the following documents:

```javascript
{
   _id: 4,
   item: 'almonds',
   qty: 5,
   price: 7,
   order_date: '2018-03-15 +10:00',
   convertedDate: ISODate("2018-03-14T14:00:00.000Z")
},
{
   _id: 3,
   item: 'ice cream',
   qty: 2,
   price: 4,
   order_date: '2018-03-15',
   convertedDate: ISODate("2018-03-15T00:00:00.000Z")
},
{
   _id: 1,
   item: 'apple',
   qty: 5,
   price: 2,
   order_date: ISODate("2018-03-20T00:00:00.000Z"),
   convertedDate: ISODate("2018-03-20T00:00:00.000Z")
},
{
   _id: 2,
   item: 'pie',
   qty: 10,
   price: 3,
   order_date: ISODate("2018-03-22T00:00:00.000Z"),
   convertedDate: ISODate("2018-03-22T00:00:00.000Z")
}
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
