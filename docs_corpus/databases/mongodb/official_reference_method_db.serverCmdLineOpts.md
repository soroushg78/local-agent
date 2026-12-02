=======================================

# db.serverCmdLineOpts() (mongosh method)

.. method:: db.serverCmdLineOpts()

   Wraps the `getCmdLineOpts`
   :term:`database command`.

   Returns a document that reports on the arguments and configuration
   options used to start the ``mongod`` or ``mongos`` instance.

   See :ref:`<configuration-options>`, `mongod`, and
   `mongos` for additional information on
   available MongoDB runtime options.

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
