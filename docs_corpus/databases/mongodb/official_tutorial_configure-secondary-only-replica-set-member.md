======================================================

# Prevent a Self-Managed Secondary from Becoming Primary

## Overview

In a replica set, by default all :term:`secondary` members are eligible to
become primary through the election process. You can use the
:rsconf:`priority <members[n].priority>` to affect the
outcome of these elections by making some members more likely to become
primary and other members less likely or unable to become primary.

Secondaries that cannot become primary are also unable to trigger
elections. In all other respects these secondaries are identical to other
secondaries.

To prevent a :term:`secondary` member from ever becoming a :term:`primary`
in a :term:`failover`, assign the secondary a priority of ``0``, as
described here. For a detailed description of secondary-only members and their purposes,
see `/core/replica-set-priority-0-member`.

## Considerations

When updating the replica configuration object, access the replica set
members in the :rsconf:`members` array with the
**array index**. The array index begins with ``0``. Do **not** confuse
this index value with the value of the
:rsconf:`members[n]._id` field in each document in
the :rsconf:`members` array.

> **Note:** 

   MongoDB does not permit the current :term:`primary` to have a priority
   of ``0``. To prevent the current primary from again becoming a primary,
   you must first step down the current primary using
   `rs.stepDown()`.

## Procedure

This tutorial uses a sample replica set with 5 members.

> **Note:** 

   - The `rs.reconfig()` shell method can force the current
     primary to step down, which causes an :ref:`election
     <replica-set-elections>`. When the primary steps down, the
     `~bin.mongod` closes all client connections. While this
     typically takes 10-20 seconds, try to make these changes during
     scheduled maintenance periods.

   - .. include:: /includes/warning-mixed-version-rs-config.rst

## Related Documents

- :rsconf:`members[n].priority`

- `/tutorial/adjust-replica-set-member-priority`

- `Replica Set Reconfiguration`

- `/core/replica-set-elections`
