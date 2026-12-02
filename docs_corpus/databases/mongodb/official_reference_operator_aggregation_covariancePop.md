====================================

# $covariancePop (expression operator)

## Definition

.. versionadded:: 5.0

.. group:: $covariancePop

Returns the population covariance of two numeric :ref:`expressions
<aggregation-expressions>` that are evaluated using documents in the
`$setWindowFields` stage :ref:`window
<setWindowFields-window>`.

:group:`$covariancePop` is only available in the
`$setWindowFields` stage.

:group:`$covariancePop` syntax:

```none
{
   $covariancePop: 
   [
      <numeric expression 1>,
      <numeric expression 2>
   ]
}
```

## Behavior

:group:`$covariancePop` behavior:

.. |covariance-method| replace:: :group:`$covarianceSamp`
.. |covariance-value| replace:: ``null``

- Ignores non-numeric values, ``null`` values, and missing fields in a
  window.

- If the window contains one document, returns ``null``.
  (Compare to |covariance-method|, which returns |covariance-value| if
  the window contains one document.)

- If the window is empty, returns ``null``.

- If the window contains a ``NaN`` value, returns ``NaN``.

- If the window contains one or more ``Infinity`` value(s) that are
  all positive or all negative, returns ``Infinity``. The returned
  ``Infinity`` value has the same sign as the ``Infinity`` values in the
  window.

- If the window contains ``Infinity`` values with different signs,
  returns ``NaN``.

- If the window contains a ``decimal`` value, returns a ``decimal``
  value.

- If none of the previous points apply, returns a ``double`` value.

The returned values in order of precedence are as follows:

- ``NaN``

- ``Infinity``

- ``decimal``

- ``double``

## Example

Create a ``cakeSales`` collection that contains cake sales in the states
of California (``CA``) and Washington (``WA``):

code-examples/tested/command-line/mongosh/aggregation/stages/setWindowFields/cake-sales-insert.snippet.cake-sales-insert.js
   :language: javascript
   :copyable: true
   :category: usage example

This example uses :group:`$covariancePop` in the
`$setWindowFields` stage to output the population covariance
values for the cake sales ``orderDate`` year and ``quantity`` values:

```javascript
db.cakeSales.aggregate( [
   {
      $setWindowFields: {
         partitionBy: "$state",
         sortBy: { orderDate: 1 },
         output: {
            covariancePopForState: {
               $covariancePop: [ { $year: "$orderDate" }, "$quantity" ],
               window: {
                  documents: [ "unbounded", "current" ]
               }
            }
         }
      }
   }
] )
```

In the example:

- ``partitionBy: "$state"`` :ref:`partitions
  <setWindowFields-partitionBy>` the documents in the collection by
  ``state``. There are partitions for ``CA`` and ``WA``.

- ``sortBy: { orderDate: 1 }`` :ref:`sorts
  <setWindowFields-sortBy>` the documents in each partition by
  ``orderDate`` in ascending order (``1``), so the earliest
  ``orderDate`` is first.

- ``output`` sets the population covariance values for the
  ``orderDate`` year and ``quantity`` values using
  :group:`$covariancePop` run in a :ref:`documents
  <setWindowFields-documents>` window.

  The `window` contains documents between
  an ``unbounded`` lower limit and the ``current`` document in the
  output. This means :group:`$covariancePop` sets the
  ``covariancePopForState`` field to the population covariance values
  for the documents between the beginning of the partition and the
  current document.

In this output, the population covariance is shown in the
``covariancePopForState`` field:

```javascript
{ "_id" : 4, "type" : "strawberry", "orderDate" : ISODate("2019-05-18T16:09:01Z"),
  "state" : "CA", "price" : 41, "quantity" : 162, "covariancePopForState" : 0 }
{ "_id" : 0, "type" : "chocolate", "orderDate" : ISODate("2020-05-18T14:10:30Z"),
  "state" : "CA", "price" : 13, "quantity" : 120, "covariancePopForState" : -10.5 }
{ "_id" : 2, "type" : "vanilla", "orderDate" : ISODate("2021-01-11T06:31:15Z"),
  "state" : "CA", "price" : 12, "quantity" : 145, "covariancePopForState" : -5.666666666666671 }
{ "_id" : 5, "type" : "strawberry", "orderDate" : ISODate("2019-01-08T06:12:03Z"),
  "state" : "WA", "price" : 43, "quantity" : 134, "covariancePopForState" : 0 }
{ "_id" : 3, "type" : "vanilla", "orderDate" : ISODate("2020-02-08T13:13:23Z"),
  "state" : "WA", "price" : 13, "quantity" : 104, "covariancePopForState" : -7.5 }
{ "_id" : 1, "type" : "chocolate", "orderDate" : ISODate("2021-03-20T11:30:05Z"),
  "state" : "WA", "price" : 14, "quantity" : 140, "covariancePopForState" : 2 }
```
