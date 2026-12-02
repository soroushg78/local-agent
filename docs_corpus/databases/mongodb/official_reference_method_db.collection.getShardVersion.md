================================================

# db.collection.getShardVersion() (mongosh method)

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for a language-specific driver, such as Node.js.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

## Definition

.. method:: db.collection.getShardVersion()

   This method returns information regarding the state of data in a
   :term:`sharded cluster` that is useful when diagnosing underlying issues
   with a sharded cluster.

   For internal and diagnostic use only.

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
