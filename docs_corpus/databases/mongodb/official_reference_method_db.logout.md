============================

# db.logout() (mongosh method)

.. method:: db.logout()

   .. deprecated:: 5.0
   
   Attempting to use the `db.logout()` method will write an 
   error message to the log once per logout attempt.

   This method will be removed in a future release.

   Ends the current authentication session. This function has no effect
   if the current session is not authenticated.

   .. |operation-name| replace:: `db.logout()`
   .. include:: /includes/note-logout-namespace.rst

   .. example::

      .. include:: /includes/fact-change-database-context.rst

      When you have set the database context and ``db`` object, you
      can use the |operation-name| to log out of database as in the
      following operation:

      .. code-block:: javascript

         db.logout()

   `db.logout()` function provides a wrapper around the
   database command `logout`.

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
