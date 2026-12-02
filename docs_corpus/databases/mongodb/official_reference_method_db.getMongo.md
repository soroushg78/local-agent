==============================

# db.getMongo() (mongosh method)

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for a language-specific driver, such as Node.js.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

.. method:: db.getMongo()

   :returns: The current database connection.

   `db.getMongo()` runs when the shell initiates. Use this
   command to test that `~bin.mongosh` has a connection to
   the proper database instance.

> **Note:** 

   The legacy `mongo` shell has a sub-command,
   ``db.getMongo().setSecondaryOk()``, which is not available in
   `mongosh`. In `mongosh`, use
   `Mongo.setReadPref()` instead.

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
