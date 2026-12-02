===================================

# $isoDayOfWeek (expression operator)

## Definition

.. expression:: $isoDayOfWeek

   Returns the weekday number in ISO 8601 format, ranging from
   ``1`` (for Monday) to ``7`` (for Sunday).

   The `$isoDayOfWeek` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $isoDayOfWeek: <dateExpression> }

   .. include:: /includes/fact-iso-date-objects.rst

## Behavior

> **Note:** ``$isoDayOfWeek`` cannot take a string as an argument.

## Example

A collection called ``birthdays`` contains the following documents:

```javascript
db.birthdays.insertMany( [
   { _id: 1, name: "Betty", birthday: ISODate("1993-09-21T00:00:00Z") },
   { _id: 2, name: "Veronica", birthday: ISODate("1981-11-07T00:00:00Z") }
] )
```

The following operation returns the weekday number for each
``birthday`` field.

```javascript
db.birthdays.aggregate( [
  {
    $project: {
      _id: 0,
      name: "$name",
      dayOfWeek: { $isoDayOfWeek: "$birthday" }
    }
  }
] )
```

The operation returns the following results:

```javascript
[
   { name: "Betty", dayOfWeek: 2 },
   { name: "Veronica", dayOfWeek: 6 }
]
```

.. seealso::

   - `/reference/operator/aggregation/isoWeekYear`
   - `/reference/operator/aggregation/isoWeek`
