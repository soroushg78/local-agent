==================================

# cursor.isClosed() (mongosh method)

.. method:: cursor.isClosed()

   .. include:: /includes/fact-mongosh-shell-method.rst

   :returns: Boolean.

   `cursor.isClosed()` returns ``true`` if the server has
   closed the cursor. 

   A closed cursor may still have documents remaining in the last
   received batch. Use `cursor.isExhausted()` or 
   `cursor.hasNext()` to check if the cursor is fully
   exhausted.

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
