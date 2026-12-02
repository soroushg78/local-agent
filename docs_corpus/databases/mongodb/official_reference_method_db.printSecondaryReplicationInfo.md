===================================================

# db.printSecondaryReplicationInfo() (mongosh method)

## Definition

.. method:: db.printSecondaryReplicationInfo()

   Prints a formatted report of the :term:`replica set` status from the
   perspective of the :term:`secondary` member of the set. The output is
   identical to the `rs.printSecondaryReplicationInfo()` method.

## Compatibility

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

## Output

.. |method| replace:: `db.printSecondaryReplicationInfo()`
.. |method-alternative| replace:: `rs.status()`

Example |method| output when run on a replica set with two secondary
members:

```javascript
source: m1.example.net:27002
{
  syncedTo: 'Mon Mar 01 2021 16:30:50 GMT-0800 (PST)',
  replLag: '0 secs (0 hrs) behind the primary '
}
---
source: m2.example.net:27003
{
  syncedTo: 'Mon Mar 01 2021 16:30:50 GMT-0800 (PST)',
  replLag: '0 secs (0 hrs) behind the primary '
}
```

> **Note:** 

   The |method| method run in `~bin.mongosh` does
   **not** return :term:`JSON`. Use |method| for manual inspection, and
   |method-alternative| in scripts.

A `delayed member` may show as ``0``
seconds behind the primary when the inactivity period on the primary is
greater than the :rsconf:`members[n].secondaryDelaySecs` value.

A member may show a negative time value behind the primary when |method|
is run. This is expected if |method| is run after a secondary replicates
a write that follows a period of inactivity, but before the secondary
receives a heartbeat from the primary with the latest :term:`optime
<optime>`.

> **Note:** 

   The lag reported by secondaries may not be representative of cluster
   health. Negative values do not indicate that the secondary is ahead
   of the primary.

   To obtain the most current status for your replica set, run |method|
   on the primary.
