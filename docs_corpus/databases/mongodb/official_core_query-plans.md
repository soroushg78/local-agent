.. _read-operations-query-optimization:
.. _query-plans-query-optimization:

# Query Plans

.. dismissible-skills-card::
   :skill: Query Optimization
   :url: https://learn.mongodb.com/skills?openTab=query

.. TODO Consider moving this to the mechanics of the index section

For any given query, the MongoDB query planner chooses and caches an
efficient query plan given the available indexes. The planner can use
either the classic multi-planner or the cost-based ranker (CBR) to
select a plan.

.. _query-plan-options:

### Query Plan Options

In the classic multi-planner, the winning plan is the query plan
that produces the most results during the trial period while performing
the least amount of work.

Starting in MongoDB 8.3, multi-planning with a cost-based ranker backup 
is the default plan selection mechanism for eligible queries. For a short trial 
period, the multi-planner attempts to find a plan capable of returning a result
within the timeframe. 

If the attempt is unsuccessful, MongoDB applies a set of rules to decide
whether the multi-planner should continue or if CBR should evaluate the plans
to determine the optimal solution. CBR evaluates each node in a plan
based on a cost function and its cardinality estimations. MongoDB selects the
plan with the lowest overall cost as the winning plan. Currently, MongoDB only
invokes the CBR for a small amount of queries.

Both ranking mechanisms store the chosen plan in the **query plan cache** and
reuse it for subsequent queries with the same
:term:`plan cache query shape`. The rest of this page describes plan
cache behavior and related concepts that apply to both mechanisms.

The following diagram illustrates the query planner logic:

> **Note:** 

   Using ``explain`` ignores all existing plan cache entries and prevents 
   the MongoDB query planner from creating a new plan cache entry.

.. _cache-entry-state:

## Plan Cache Entry State

Each plan cache query shape is associated with one of three states in 
the cache:

See `query-plans-plan-cache-flushes` for additional scenarios that trigger
changes to the plan cache.

## Query Plan and Cache Information

To view the query plan information for a given query, you can use
`db.collection.explain()` or the `cursor.explain()` .

To view plan cache information for a collection, you can use the 
`$planCacheStats` aggregation stage.

.. _query-plans-query-revision:

.. _query-plans-plan-cache-flushes:

## Plan Cache Flushes

The query plan cache does not persist if a `~bin.mongod`
restarts or shuts down. In addition:

- Any DDL event clears the plan cache for the relevant collection.
  Example DDL events include dropping a collection, and creating,
  deleting, or hiding an index.

- Least recently used (LRU) cache replacement mechanism clears the
  least recently accessed cache entry, regardless of state.

Users can also:

- Manually clear the entire plan cache using the
  `PlanCache.clear()` method.

- Manually clear specific plan cache entries using the
  `PlanCache.clearPlansByQuery()` method.

.. seealso::

   `query-hash-plan-cache-key`

## Plan Cache Debug Info Size Limit

Starting in MongoDB 5.0, the
`plan cache` will save full 
``plan cache`` entries only if the cumulative size of the 
``plan caches`` for all collections is lower than 0.5 GB. When the 
cumulative size of the ``plan caches`` for all collections exceeds this 
threshold, additional ``plan cache`` entries are stored without the 
following debug information:

- `createdFromQuery`
- `cachedPlan`
- `creationExecStats`
- `candidatePlanScores`

The estimated size in bytes of a ``plan cache`` entry is available in
the output of `$planCacheStats`.

.. _query-hash-plan-cache-key:

## planCacheShapeHash and planCacheKey

.. _query-hash:

### planCacheShapeHash

.. _plan-cache-key:

### planCacheKey

For example, consider the ``movies`` collection with the following
indexes:
 
code-examples/tested/command-line/mongosh/core/query-plans/create-indexes.snippet.create-indexes.js
   :language: javascript
   :copyable: true
   :category: usage example

The following queries on the collection have the same shape:

code-examples/tested/command-line/mongosh/core/query-plans/same-shape-query-1.snippet.same-shape-query-1.js
   :language: javascript
   :copyable: true
   :category: usage example

code-examples/tested/command-line/mongosh/core/query-plans/same-shape-query-2.snippet.same-shape-query-2.js
   :language: javascript
   :copyable: true
   :category: usage example

Given these queries, the index with the :ref:`partial filter expression
<partial-index-query-coverage>` can support query operation 2 but *not*
support query operation 1. Since the indexes available to support query operation 1
differs from query operation 2, the two queries have different
``planCacheKey``.

If one of the indexes were dropped, or if a new index ``{ year: 1,
title: 1 }`` were added, the ``planCacheKey`` for both query
operations will change.

### Availability

The ``planCacheShapeHash`` and ``planCacheKey`` are available in:

- `explain() output` fields:
  
  - :data:`queryPlanner.planCacheShapeHash <explain.queryPlanner.planCacheShapeHash>`
  - :data:`queryPlanner.planCacheKey <explain.queryPlanner.planCacheKey>`

  .. include:: /includes/plan-cache-rename.rst

- `profiler log messages`
  and :ref:`diagnostic log messages (i.e. mongod/mongos log
  messages)<log-messages-ref>` when logging slow queries.

- `$planCacheStats` aggregation stage

- ``PlanCache.listQueryShapes()``
  method/``planCacheListQueryShapes`` command

- ``PlanCache.getPlansByQuery()``
  method/``planCacheListPlans`` command

.. _index-filters:

## Index Filters

Index filters are set with the `planCacheSetFilter` command
and determine which indexes the planner evaluates for a :term:`query
shape`. A plan cache query shape consists of a combination of query, sort, and
projection specifications. If an index filter exists for a given query
shape, the planner only considers those indexes specified in the
filter.

When an index filter exists for the plan cache query shape, MongoDB ignores the
`~cursor.hint()`. To see whether MongoDB applied an index
filter for a query shape, check the :data:`~explain.queryPlanner.indexFilterSet`
field of either the `db.collection.explain()` or the
`cursor.explain()` method.

Index filters only affect which indexes the planner evaluates; the
planner may still select the collection scan as the winning plan for
a given plan cache query shape.

Index filters exist for the duration of the server process and do not
persist after shutdown. MongoDB also provides a command to manually remove
filters.

Because index filters override the expected behavior of the planner
as well as the `~cursor.hint()` method, use index filters
sparingly.

Starting in MongoDB 6.0, an index filter uses the :ref:`collation
<collation>` previously set using the `planCacheSetFilter`
command.

Starting in MongoDB 8.0, use query settings instead of adding
`index filters`. Index filters are deprecated
starting in MongoDB 8.0.

Query settings have more functionality than index filters. Also, index
filters aren't persistent and you cannot easily create index filters for
all cluster nodes. To add query settings and explore examples, see
`setQuerySettings`.

.. seealso::

   - `planCacheListFilters`
   - `planCacheClearFilters`
   - `planCacheSetFilter`
   - `manual-indexing-strategies`
