.. _replica-set-hidden-configuration:
.. _replica-set-hidden-members:

# Hidden Replica Set Members

A hidden member maintains a copy of the :term:`primary's <primary>`
data set but is **invisible** to client applications. Hidden members
are good for workloads with different usage patterns from the other
members in the :term:`replica set`. Hidden members must always be
`priority 0 members` and
so **cannot become primary**. The `db.hello()` method does not
display hidden members. Hidden members, however, **may vote** in
`elections`.

## Behavior

### Read Operations

You can only read from a hidden member if you directly connect to the
node. If you connect to a cluster without directly connecting to the hidden 
node, you cannot run queries on the hidden node. As a result, these
members receive no traffic other than basic replication. Use hidden
members for dedicated tasks such as reporting and
backups.

> **Note:** 

   If your replica set contains :doc:`delayed members
   </core/replica-set-delayed-member>` ensure that the delayed
   members are hidden and non-voting. 

   Hiding delayed replica set members prevents applications from seeing 
   and querying delayed data without a direct connection to that member.
   Making delayed replica set members non-voting means they will not 
   count towards acknowledging write operations with write concern 
   :writeconcern:`"majority"`.

   If you do not hide delayed members and one or more nodes 
   become unavailable, the replica set has to wait for the delayed 
   member and the commit point lags. A lagged commit point can lead to
   performance issues.

   For example, consider a Primary-Secondary-Delayed replica set
   configuration where the delayed secondary is voting with a 10
   minute delay.

   With one non-delayed secondary unavailable, the degraded configuration
   of Primary-Delayed must wait at least 10 minutes to acknowledge a write
   operation with :writeconcern:`"majority"`. The majority commit point 
   will take longer to advance, leading to cache pressure similar 
   performance issues with a
   `Primary with a Secondary and an Arbiter`
   (PSA) replica set.

   For more information on the majority commit point, see 
   :doc:`Causal Consistency and Read and Write Concerns
   </core/causal-consistency-read-write-concerns>`. For additional 
   details on resolving performance issues see the
   `replica set maintenance tutorial`.

In sharded clusters, you cannot access hidden nodes through
`~bin.mongos`. Directly connecting to these nodes to read data
can result in data inconsistency or loss. Instead, to achieve workload
isolation, use
`tag-based read preferences`.

> **Note:** 

   .. include:: /includes/fact-cannot-connect-directly-to-shards.rst
      :start-after: start-note
      :end-before: end-short-note

### Voting

Hidden members *may* vote in replica set elections. If you stop a
voting hidden member, ensure that the set has an active majority or the
:term:`primary` will step down. 

For the purposes of backups,

- .. include:: /includes/extracts/wt-fsync-lock-compatibility.rst

### Write Concern

Hidden replica set members can acknowledge write operations issued
with :writeconcern:`w: \<number\> <\<number\>>`. For write operations
issued with :writeconcern:`w : "majority" <"majority">`, however,
hidden members must also be voting members (i.e. :rsconf:`members[n].votes`
greater than ``0``) to acknowledge the ``"majority"`` write operation.
Non-voting replica set members (i.e. :rsconf:`members[n].votes` 
is ``0``) cannot contribute to acknowledging write operations with 
``majority`` write concern.

## Further Reading

For more information about backing up MongoDB databases,
see `/core/backups`. To configure a hidden member, see
`/tutorial/configure-a-hidden-replica-set-member`.
