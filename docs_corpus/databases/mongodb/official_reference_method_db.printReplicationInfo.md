==========================================

# db.printReplicationInfo() (mongosh method)

## Definition

.. method:: db.printReplicationInfo()

   Prints a formatted report of the replica set member's :term:`oplog`.
   The displayed report formats the data returned by
   `db.getReplicationInfo()`.

   The output of `db.printReplicationInfo()` is identical to
   that of `rs.printReplicationInfo()`.

   .. |method| replace:: `db.printReplicationInfo()`
   .. |method-alternative| replace:: `db.getReplicationInfo()`

   .. include:: /includes/note-method-does-not-return-json.rst

## Output Example

The following example is a sample output from the
|method| method run on the primary:

```none
configured oplog size:   192MB
log length start to end: 65422secs (18.17hrs)
oplog first event time:  Mon Jun 23 2014 17:47:18 GMT-0400 (EDT)
oplog last event time:   Tue Jun 24 2014 11:57:40 GMT-0400 (EDT)
now:                     Thu Jun 26 2014 14:24:39 GMT-0400 (EDT)
```

## Output Fields

|method| formats and prints the data returned by
`db.getReplicationInfo()`:
   
configured oplog size
   Displays the :data:`db.getReplicationInfo().logSizeMB` value.

log length start to end
   Displays the :data:`db.getReplicationInfo().timeDiff` and
   :data:`db.getReplicationInfo().timeDiffHours` values.

oplog first event time
   Displays the :data:`db.getReplicationInfo().tFirst`.

oplog last event time
   Displays the :data:`db.getReplicationInfo().tLast`.

now
   Displays the :data:`db.getReplicationInfo().now`.

See `db.getReplicationInfo()` for description of the data.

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
