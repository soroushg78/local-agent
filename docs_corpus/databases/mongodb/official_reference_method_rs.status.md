============================

# rs.status() (mongosh method)

## Definition

.. method:: rs.status()

   Returns the replica set status from the point of view of the member
   where the method is run. 

   .. |dbcommand| replace:: `replSetGetStatus` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   This output reflects the current status of the replica set, using
   data derived from the heartbeat packets sent by the other members
   of the replica set.

## Compatibility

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

## Output

For an example and details on the output, see :ref:`replSetGetStatus
<rs-status-output>`.

If you run the `~bin.mongosh` helper method `rs.status()` 
(or the `replSetGetStatus` command) on a member during its 
`initial sync` (i.e. :replstate:`STARTUP2` 
state), the command returns :data:`replSetGetStatus.initialSyncStatus`
metrics.
      
Once the member completes its initial sync, the
:data:`replSetGetStatus.initialSyncStatus` metrics becomes unavailable.
