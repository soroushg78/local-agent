===============================================

# Change a Self-Managed Replica Set to WiredTiger

> **Note:** 

   - .. include:: /includes/collMod-note.rst

   - You must upgrade to WiredTiger. MongoDB removed the deprecated MMAPv1 
     storage engine in version 4.2. 

Use this tutorial to update a replica set to use :ref:`WiredTiger
<storage-wiredtiger>`. The procedure updates the replica set in a
rolling fashion to avoid downtime.

## Considerations

Replica sets can have members with different storage engines. As such,
you can update members to use the WiredTiger storage engine in a
rolling fashion.

.. _rs-mmapv1-wt-4.0-psa:

### PSA 3-member Architecture

The :readconcern:`"majority"` read concern, available for WiredTiger, 
is enabled by default. However, in three-member replica sets with a 
primary-secondary-arbiter (PSA) architecture, you can disable the 
:readconcern:`"majority"` read concern. 
Disabling the :readconcern:`"majority"` read concern for a three-member 
PSA architecture avoids possible cache-pressure build up.

The `procedure`
below disables :readconcern:`"majority"` read concern for
PSA architecture by including
:option:`--enableMajorityReadConcern false <mongod
--enableMajorityReadConcern>`.  

> **Note:** 

   .. include:: /includes/extracts/changestream-disable-rc-majority.rst

For more information on PSA architecture and read concern
:readconcern:`"majority"`,
see `disable-read-concern-majority`.

### Default Bind to Localhost

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

### XFS and WiredTiger

With the WiredTiger storage engine, using XFS for data bearing nodes is
recommended on Linux. For more information, see
`prod-notes-linux-file-system`.

### MMAPv1 Only Restrictions

Once upgraded to WiredTiger, your WiredTiger deployment is **not**
subject to the following MMAPv1-only restrictions:

.. _change-replica-set-wiredtiger-procedure:

## Procedure

The following procedure updates the replica set in a rolling fashion.
The procedure updates the :term:`secondary` members first, then steps
down the :term:`primary`, and updates the stepped-down member.

To update a member to WiredTiger, the procedure removes a member's
data, starts `~bin.mongod` with WiredTiger, and performs an
`initial sync`.

### A. Update the secondary members to WiredTiger.

Update the secondary members one at a time:

Repeat the steps for the remaining secondary members, updating them one
at a time.

### B. Step down the primary.

> **Note:** 

   If updating all members of the replica set to use WiredTiger, ensure
   that all secondary members have been updated first before updating
   the primary.

Once all the secondary members have been upgraded to WiredTiger,
connect `~bin.mongosh` to the primary and use
`rs.stepDown()` to step down the primary and force an election
of a new primary.

```javascript
rs.stepDown()
```

### C. Update the stepped down primary.

When the primary has stepped down and become a secondary, update the
secondary to use WiredTiger as before:

.. |seemore| replace:: See `rs-mmapv1-wt-4.0-psa`.
