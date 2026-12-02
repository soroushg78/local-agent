=============================

# $toBool (expression operator)

## Definition

.. expression:: $toBool

   Converts a value to a boolean.

   `$toBool` has the following syntax:

   .. code-block:: javascript

      {
         $toBool: <expression>
      }

   The `$toBool` takes any valid :ref:`expression
   <aggregation-expressions>`.

   The `$toBool` is a shorthand for the following
   `$convert` expression:

   .. code-block:: javascript

      { $convert: { input: <expression>, to: "bool" } }

   .. seealso::

      `$convert`

## Behavior

The following table lists the input types that can be converted to a
boolean:

.. |null-description| replace:: Returns null

To learn more about data types in MongoDB, see `bson-types`.

The following table lists some conversion to boolean examples:

## Example

Create a collection ``orders`` with the following documents:

```javascript
db.orders.insertMany( [
   { _id: 1, item: "apple",  qty: 5, shipped: true },
   { _id: 2, item: "pie",  qty: 10, shipped: 0  },
   { _id: 3, item: "ice cream", shipped: 1 },
   { _id: 4, item: "almonds", qty: 2, shipped: "true" },
   { _id: 5, item: "pecans", shipped: "false" },  // Note: All strings convert to true
   { _id: 6, item: "nougat", shipped: ""  }       // Note: All strings convert to true
] )
```

The following aggregation operation on the ``orders`` collection
converts the ``shipped`` to a boolean value before finding the
unshipped orders:

```javascript
// Define stage to add convertedShippedFlag field with the converted shipped value
// Because all strings convert to true, include specific handling for "false" and "" 

shippedConversionStage = {
   $addFields: {
      convertedShippedFlag: { 
         $switch: { 
            branches: [
              { case: { $eq: [ "$shipped", "false" ] }, then: false } , 
              { case: { $eq: [ "$shipped", "" ] }, then: false }
            ],
            default: { $toBool: "$shipped" }
        }
      }
   }
};

// Define stage to filter documents and pass only the unshipped orders

unshippedMatchStage = {
   $match: { "convertedShippedFlag": false }
};

db.orders.aggregate( [
  shippedConversionStage,
  unshippedMatchStage
] )
```

The operation returns the following document:

```javascript
{ "_id" : 2, "item" : "pie", "qty" : 10, "shipped" : 0, "convertedShippedFlag" : false }
{ "_id" : 5, "item" : "pecans", "shipped" : "false", "convertedShippedFlag" : false }
{ "_id" : 6, "item" : "nougat", "shipped" : "", "convertedShippedFlag" : false }
```

> **Note:** 

   If the conversion operation encounters an error, the aggregation
   operation stops and throws an error. To override this behavior, use
   `$convert` instead.
