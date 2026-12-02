==================================

# $isoWeekYear (expression operator)

## Definition

.. expression:: $isoWeekYear

   Returns the year number in ISO 8601 format. The year starts
   with the Monday of week 1 and ends with the Sunday of the
   last week.

   The `$isoWeekYear` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $isoWeekYear: <dateExpression> }

   .. include:: /includes/fact-iso-date-objects.rst

## Behavior

> **Note:** ``$isoWeekYear`` cannot take a string as an argument.

## Example

A collection called ``anniversaries`` contains the following documents:

```javascript
{ "_id" : 1, "date" : ISODate("2016-01-01T00:00:00Z") }
{ "_id" : 2, "date" : ISODate("2016-01-04T00:00:00Z") }
{ "_id" : 3, "date" : ISODate("2015-01-01T00:00:00Z") }
{ "_id" : 4, "date" : ISODate("2014-04-21T00:00:00Z") }
```

The following operation returns the year number in ISO 8601
format for each ``date`` field.

```javascript
db.anniversaries.aggregate( [
  {
    $project: {
      yearNumber: { $isoWeekYear: "$date" }
    }
  }
] )
```

The operation returns the following results:

```javascript
{ "_id" : 1, "yearNumber" : 2015 }
{ "_id" : 2, "yearNumber" : 2016 }
{ "_id" : 3, "yearNumber" : 2015 }
{ "_id" : 4, "yearNumber" : 2014 }
```

.. seealso::

   - `/reference/operator/aggregation/isoDayOfWeek`
   - `/reference/operator/aggregation/isoWeek`
