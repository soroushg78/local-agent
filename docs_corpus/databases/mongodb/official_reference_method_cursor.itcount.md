=================================

# cursor.itcount() (mongosh method)

## Definition

.. method:: cursor.itcount()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Counts the number of documents remaining in a cursor.

   `~cursor.itcount()` is similar to `cursor.count()`, but
   actually executes the query on an existing iterator, exhausting its contents
   in the process.

   The `~cursor.itcount()` method has the following
   prototype form:

   .. code-block:: javascript

      db.collection.find(<query>).itcount()

   .. seealso::

      `cursor.count()`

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
