.. _cursor-maxAwaitTimeMS:

# cursor.maxAwaitTimeMS() (mongosh method)

## Definition

.. method:: cursor.maxAwaitTimeMS(<time limit>)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specifies the maximum time for the server to wait for new documents
   that match a `tailable cursor`
   query on a `capped collection`. For
   more information on iterating a cursor returned by a query, see:
   `read-operations-cursors`.

   The `~cursor.maxAwaitTimeMS()` method has the following
   prototype form:

   .. code-block:: javascript

      db.collection.find(
         { <query> },
         { <projection> }
      ).tailable( { awaitData: true } ).maxAwaitTimeMS( <milliseconds> )

   The `~cursor.maxAwaitTimeMS()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description

      * - ``milliseconds``
        - integer
        - Specifies a maximum wait time for new documents.

> **Note:** 

   This method, `~cursor.maxAwaitTimeMS()`, sets a limit on how
   long a `tailable cursor` waits
   for the next response. `~cursor.maxTimeMS()` sets a limit on
   total processing time.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Example

Query the `capped` ``sales`` collection
to find agent Mary Kay's weekly sales totals:

```javascript
db.sales.find( 
   { agent: "Mary Kay" },
   { _id: 0, agent: 1, weeklyTotal: 1  }
).tailable( { awaitData: true } ).maxAwaitTimeMS( 1000 )
```

The highlighted line creates a :ref:`tailable cursor
<tailable-cursors-landing-page>` on the ``sales`` collection. The
`~cursor.maxAwaitTimeMS()` sets a one second maximum wait time
for the next cursor update.
