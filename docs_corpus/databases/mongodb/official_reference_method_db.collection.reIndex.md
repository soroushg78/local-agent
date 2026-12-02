========================================

# db.collection.reIndex() (mongosh method)

## Definition

.. method:: db.collection.reIndex()
   
   .. deprecated:: 6.0
   
   Attempting to run the `db.collection.reIndex()` method 
   writes a warning message to the log.

   .. |dbcommand| replace:: `reIndex` command

   The `db.collection.reIndex()` drops all indexes on a
   collection and recreates them. This operation may be expensive for
   collections that have a large amount of data and/or a large number
   of indexes.

   .. warning::

      - `db.collection.reIndex()` may only be run on 
        :term:`standalone` instances. 
      - For most users, the `db.collection.reIndex()` command 
        is unnecessary.

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments: 

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

> **Note:** 

   This command is not supported in {+atlas+} clusters.
   For information on Atlas support for all commands, 
   see :atlas:`Unsupported Commands </unsupported-commands>`.

## Behavior

For MongoDB 5.0 or later, `db.collection.reIndex()` may only be 
run on :term:`standalone` instances.

### Resource Locking

`db.collection.reIndex()` obtains an exclusive (W) lock on the 
collection and blocks other operations on the collection until it completes.

For more information on locking in MongoDB, see `/faq/concurrency`.

.. seealso::

   `/indexes`
