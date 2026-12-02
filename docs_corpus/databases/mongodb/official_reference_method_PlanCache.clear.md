==================================

# PlanCache.clear() (mongosh method)

## Definition

.. method:: PlanCache.clear()

   Removes all cached query plans for a collection.

   .. |dbcommand| replace:: `planCacheClear` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   The method is only available from the :method:`plan cache object
   <db.collection.getPlanCache()>` of a specific collection; i.e.

   .. code-block:: javascript

      db.collection.getPlanCache().clear()

   For example, to clear the cache for the ``orders`` collection:

   .. code-block:: javascript

      db.orders.getPlanCache().clear()

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Required Access

On systems running with :setting:`~security.authorization`, a user must have access that
includes the :authaction:`planCacheWrite` action.

.. seealso::

   - `db.collection.getPlanCache()`
   - `PlanCache.clearPlansByQuery()`
