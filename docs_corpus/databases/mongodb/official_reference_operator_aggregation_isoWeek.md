==============================

# $isoWeek (expression operator)

## Definition

.. expression:: $isoWeek

   Returns the week number in ISO 8601 format, ranging from ``1`` to
   ``53``. Week numbers start at ``1`` with the week (Monday through
   Sunday) that contains the year's first Thursday.

   The `$isoWeek` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $isoWeek: <dateExpression> }

   .. include:: /includes/fact-iso-date-objects.rst

## Behavior

> **Note:** ``$isoWeek`` cannot take a string as an argument.

## Example

A collection called ``deliveries`` contains the following documents:

```javascript
db.deliveries.insertMany( [
   { _id: 1, date: ISODate("2006-10-24T00:00:00Z"), city: "Boston" },
   { _id: 2, date: ISODate("2011-08-18T00:00:00Z"), city: "Detroit" }
] )
```

The following operation returns the week number for each ``date`` field.

```javascript
db.deliveries.aggregate( [
  {
    $project: {
      _id: 0,
      city: "$city",
      weekNumber: { $isoWeek: "$date" }
    }
  }
] )
```

The operation returns the following results:

```javascript
[
   { city: "Boston", weekNumber: 43 },
   { city: "Detroit", weekNumber: 33 }
]
```

.. seealso::

   - `/reference/operator/aggregation/isoDayOfWeek`
   - `/reference/operator/aggregation/isoWeekYear`
