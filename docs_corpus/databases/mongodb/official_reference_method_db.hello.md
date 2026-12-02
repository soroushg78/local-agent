===========================

# db.hello() (mongosh method)

.. method:: db.hello()

   .. versionadded:: 5.0

   Returns a document that describes the role of the `~bin.mongod`
   instance.

   If the `~bin.mongod` is a member of a :term:`replica set`, then
   the :data:`~hello.isWritablePrimary` and :data:`~hello.secondary`
   fields report if the instance is the :term:`primary` or if it is a
   :term:`secondary` member of the replica set.

   .. see::

      `hello` for the complete documentation of
      the output of `db.hello()`.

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
