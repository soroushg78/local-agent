=============================================

# db.collection.getPlanCache() (mongosh method)

## Definition

.. method:: db.collection.getPlanCache()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Returns an interface to access the query plan cache for a
   collection. The interface provides methods to view and clear the
   query plan cache.

   :returns: Interface to access the query plan cache.

   .. include:: /includes/fact-query-optimizer-cache-behavior.rst

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

### Query Settings

Starting in MongoDB 8.0, use query settings instead of adding
`index filters`. Index filters are deprecated
starting in MongoDB 8.0.

Query settings have more functionality than index filters. Also, index
filters aren't persistent and you cannot easily create index filters for
all cluster nodes. To add query settings and explore examples, see
`setQuerySettings`.

## Methods

The following methods are available through the interface:

   

   * - `PlanCache.clearPlansByQuery()`

     - Clears the cached query plans for the specified :term:`plan cache query shape`.
       Accessible through the plan cache object of a specific collection,
       i.e. ``db.collection.getPlanCache().clearPlansByQuery()``
   

   * - `PlanCache.clear()`

     - Clears all the cached query plans for a collection.
       Accessible through the plan cache object of a specific collection,
       i.e. ``db.collection.getPlanCache().clear()``.
   
   * - `PlanCache.list()`

     - Returns the plan cache information for a collection. Accessible
       through the plan cache object of a specific collection, i.e.
       ``db.collection.getPlanCache().list()``.
