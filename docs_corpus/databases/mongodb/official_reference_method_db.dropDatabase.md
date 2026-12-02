==================================

# db.dropDatabase() (mongosh method)

## Definition

.. method:: db.dropDatabase(<writeConcern>)

   Removes the current database, deleting the associated data files.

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

## Syntax

``db.dropDatabase()`` takes an optional parameter:

## Behavior

``dropDatabase()`` wraps the `dropDatabase` command.

### Locks

The operation takes an exclusive (X)
database lock only.

### User Management

This command does not delete the
`users` associated with the current
database. To drop the associated users, run the
`dropAllUsersFromDatabase` command in the database you are
deleting.

### Indexes

For replica sets or shard replica sets, aborting an index on the primary
does not simultaneously abort secondary index builds. MongoDB attempts
to abort the in-progress builds for the specified indexes on the
:term:`primary` and if successful creates an associated ``abort``
:term:`oplog` entry. :term:`Secondary <secondary>` members with
replicated in-progress builds wait for a commit or abort oplog entry
from the primary before either committing or aborting the index build.

.. _db.dropDatabase-wc:

### Replica Set and Sharded Clusters

Replica Sets
   At minimum, ``dropDatabase()`` waits until all collection drops in
   the database have propagated to a majority of the replica set
   members, using write concern :writeconcern:`"majority"`.

   You can specify a write concern to the method. If you specify a write concern 
   that requires acknowledgment from fewer than the majority, the method uses 
   write concern :writeconcern:`"majority"`.

   If you specify a write concern that requires acknowledgment from
   more than the majority, the method uses the specified write concern.

Sharded Clusters
   .. include:: /includes/extracts/mongos-operations-wc-drop-database.rst

   .. include:: /includes/warning-dropDatabase-shardedCluster.rst

   .. include:: /includes/extracts/5.0-changes-dropdatabase-sharding.rst

### Change Streams

The ``db.dropDatabase()`` method and `dropDatabase`
command create an `change-event-invalidate` for any
`/changeStreams` opened on the dropped database or its
collections.

## Example

The following example in `~bin.mongosh` uses the ``use
<database>`` operation to switch the current database to the ``temp``
database and then uses ``dropDatabase()`` to drop the ``temp``
database:

```javascript
use temp
db.dropDatabase()
```

.. seealso::

   `dropDatabase`
