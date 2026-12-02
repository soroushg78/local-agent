============================

# $month (expression operator)

## Definition

.. expression:: $month

   Returns the month of a date as a number between 1 and 12.

   The `$month` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $month: <dateExpression> }

   .. include:: /includes/fact-iso-date-objects.rst

## Behavior

   * - .. code-block:: javascript
          :copyable: false

          { $month: {
              date: ISODate("2000-01-01T00:00:00Z"),
              timezone: "-0500"
          } }

     - 12

   * - .. code-block:: javascript
          :copyable: false

          { $month: "March 28, 1976" }

     - ``error``

   * - .. code-block:: javascript
          :copyable: false

          { $month: {
              date: Date("2016-01-01"),
              timezone: "-0500"
          } }

     - ``error``

   * - .. code-block:: javascript
          :copyable: false

          { $month: "2009-04-09" }

     - ``error``

> **Note:** ``$month`` cannot take a string as an argument.

## Example

Consider a ``sales`` collection with the following document:

```javascript
db.sales.insertOne(
   {
     "_id" : 1,
     "item" : "abc",
     "price" : 10,
     "quantity" : 2,
     "date" : ISODate("2014-01-01T08:15:39.736Z")
   }
)
```

The following aggregation uses the `$month` and other
date operators to break down the ``date`` field:

```javascript
db.sales.aggregate(
   [
     {
       $project:
         {
           year: { $year: "$date" },
           month: { $month: "$date" },
           day: { $dayOfMonth: "$date" },
           hour: { $hour: "$date" },
           minutes: { $minute: "$date" },
           seconds: { $second: "$date" },
           milliseconds: { $millisecond: "$date" },
           dayOfYear: { $dayOfYear: "$date" },
           dayOfWeek: { $dayOfWeek: "$date" },
           week: { $week: "$date" }
         }
     }
   ]
)
```

The operation returns the following result:

```javascript
{
  "_id" : 1,
  "year" : 2014,
  "month" : 1,
  "day" : 1,
  "hour" : 8,
  "minutes" : 15,
  "seconds" : 39,
  "milliseconds" : 736,
  "dayOfYear" : 1,
  "dayOfWeek" : 4,
  "week" : 0
}
```
