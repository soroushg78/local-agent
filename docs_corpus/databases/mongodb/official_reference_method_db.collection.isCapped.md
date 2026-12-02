===========================================

# db.collection.isCapped() (mongosh method)

## Definition

.. method:: db.collection.isCapped()

   .. |dbcommand| replace:: :data:`~collStats.capped` field returned by the 
      `collStats` command

   :returns: Returns ``true`` if the collection is a :term:`capped
             collection`, otherwise returns ``false``.

   .. seealso::

      `/core/capped-collections`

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
