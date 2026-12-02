===============================

# cursor.close() (mongosh method)

## Definition

.. method:: cursor.close()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Instructs the server to close a `cursor`
   and free associated server resources. The server will automatically close
   cursors that have no remaining results, as well as cursors that have been
   idle for a period of time and lack the `cursor.noCursorTimeout()`
   option.

   The `~cursor.close()` method has the following
   prototype form:

   .. code-block:: javascript

      db.collection.find(<query>).close()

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
