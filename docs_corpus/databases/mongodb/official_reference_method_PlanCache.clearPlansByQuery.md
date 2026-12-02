==============================================

# PlanCache.clearPlansByQuery() (mongosh method)

## Definition

.. method:: PlanCache.clearPlansByQuery( <query>, <projection>, <sort> )

   Clears the cached query plans for the specified :term:`plan cache query shape`.

   .. |dbcommand| replace:: `planCacheClear` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   The method is only available from the :method:`plan cache object
   <db.collection.getPlanCache()>` of a specific collection; i.e.

   .. code-block:: javascript

      db.collection.getPlanCache().clearPlansByQuery( <query>, <projection>, <sort>, <collation> )

   The `PlanCache.clearPlansByQuery()` method accepts the
   following parameters:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``query``
   
        - document
   
        - The query predicate of the plan cache query shape. Only the structure
          of the predicate, including the field names, are significant to the
          shape; the values in the query predicate are insignificant.
          
          
   
      * - ``projection``
   
        - document
   
        - Optional. The projection associated with the plan cache query shape. Required if
          specifying the ``sort`` parameter.
          
          
   
      * - ``sort``
   
        - document
   
        - Optional. The sort associated with the plan cache query shape.

      * - ``collation`` 

        - document

        - .. include:: /includes/extracts/collation-option.rst

   To see the query shapes for which cached query plans exist, see
   `planCacheStats-examples`.

Starting in MongoDB 8.0, use query settings instead of adding
`index filters`. Index filters are deprecated
starting in MongoDB 8.0.

Query settings have more functionality than index filters. Also, index
filters aren't persistent and you cannot easily create index filters for
all cluster nodes. To add query settings and explore examples, see
`setQuerySettings`.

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

## Example

If a collection ``orders`` has the following plan cache query shape:

```javascript
{
    "query" : { "qty" : { "$gt" : 10 } },
    "sort" : { "ord_date" : 1 },
    "collation" : { locale : "fr" },
    "projection" : { },
    "planCacheShapeHash" : "9AAD95BE" 
  }
```

> **Note:** 

   .. include:: /includes/plan-cache-rename.rst

The following operation removes the query plan cached for the shape:

```javascript
db.orders.getPlanCache().clearPlansByQuery(
   { "qty" : { "$gt" : 10 } },
   { },
   { "ord_date" : 1 },
   { locale: "fr" }
)
```

.. seealso::

   - `db.collection.getPlanCache()`
   - ``PlanCache.listQueryShapes()``
   - `PlanCache.clear()`
