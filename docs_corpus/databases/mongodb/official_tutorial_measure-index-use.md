.. _index-measure-index-use:
.. _indexes-measuring-use:

# Measure Index Use

## Get Index Access Information with ``$indexStats``

Use the `$indexStats` aggregation stage to get statistics
regarding the use of each index for a collection. For example, the
following aggregation operation returns statistics on the index use on
the ``orders`` collection:

```javascript
db.orders.aggregate( [ { $indexStats: { } } ] )
```

> **Note:** 

   `$indexStats` reports index usage metrics in the
   `accesses` field only for the node
   where the query runs. For more comprehensive index usage statistics,
   run `$indexStats` on each node in the cluster.

.. seealso::

   `$indexStats`

## Return Query Plan with ``explain()``

Use the `db.collection.explain()` or the
`cursor.explain()` method in :ref:`executionStats
<explain-method-executionStats>` mode to return statistics about the
query process, including the index used, the number of documents
scanned, and the time the query takes to process in milliseconds.

Run `db.collection.explain()` or the `cursor.explain()`
method in `allPlansExecution`
mode to view partial execution statistics collected during plan
selection.

.. seealso::

   `plan-cache-key`

## Control Index Use with ``hint()``

To *force* MongoDB to use a particular index for a
`db.collection.find()` operation, specify the index with the
`~cursor.hint()` method. Append the `~cursor.hint()`
method to the `~db.collection.find()` method. Consider the
following example:

```javascript
db.people.find(
   { name: "John Doe", zipcode: { $gt: "63000" } }
).hint( { zipcode: 1 } )
```

To view the execution statistics for a specific index, append to the
`db.collection.find()` the `~cursor.hint()` method
followed by `cursor.explain()`, e.g.:

```javascript
db.people.find(
   { name: "John Doe", zipcode: { $gt: "63000" } }
).hint( { zipcode: 1 } ).explain("executionStats")
```

Or, append `~cursor.hint()` method to
`db.collection.explain().find()`:

```javascript
db.people.explain("executionStats").find(
   { name: "John Doe", zipcode: { $gt: "63000" } }
).hint( { zipcode: 1 } )
```

Specify the ``$natural`` operator to the `~cursor.hint()`
method to prevent MongoDB from using *any* index:

```javascript
db.people.find(
   { name: "John Doe", zipcode: { $gt: "63000" } }
).hint( { $natural: 1 } )
```

## Index Metrics

In addition to the `$indexStats` aggregation stage, MongoDB
provides various index statistics that you may want to consider when
analyzing index use for your database:

- In the output of `serverStatus`:

  - :serverstatus:`metrics.queryExecutor.scanned`
  - :serverstatus:`metrics.operation.scanAndOrder`

- In the output of `collStats`:

  - :data:`~collStats.totalIndexSize`
  - :data:`~collStats.indexSizes`

- In the output of `dbStats`:

  - :data:`dbStats.indexes`
  - :data:`dbStats.indexSize`
