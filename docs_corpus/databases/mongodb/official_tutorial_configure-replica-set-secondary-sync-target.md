================================================

# Configure a Self-Managed Secondary's Sync Target

## Overview

Secondaries capture data from the primary member to maintain an up to date
copy of the sets' data. However, by default secondaries may automatically
change their sync targets to secondary members based on changes in the
ping time between members and the state of other members' replication. See
`/core/replica-set-sync` and
`chained-replication` for more information.

For some deployments, implementing a custom replication sync topology may
be more effective than the default sync target selection logic. MongoDB
provides the ability to specify a host to use as a sync target.

To temporarily override the default sync target selection logic, you
may manually configure a :term:`secondary` member's sync target to
temporarily pull :term:`oplog` entries. The following provide access to
this functionality:

- `replSetSyncFrom` command, or

- `rs.syncFrom()` helper in `~bin.mongosh`

## Considerations

## Procedure

To use the `replSetSyncFrom` command in `~bin.mongosh`:

```javascript
db.adminCommand( { replSetSyncFrom: "hostname<:port>" } );
```

To use the `rs.syncFrom()` helper in `~bin.mongosh`:

```javascript
rs.syncFrom("hostname<:port>");
```
