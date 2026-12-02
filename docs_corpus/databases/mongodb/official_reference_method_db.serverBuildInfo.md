=====================================

# db.serverBuildInfo() (mongosh method)

.. method:: db.serverBuildInfo()

   Provides a wrapper around the `buildInfo` :term:`database
   command`. `buildInfo` returns a document that contains
   an overview of parameters used to compile this `~bin.mongod`
   instance.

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
