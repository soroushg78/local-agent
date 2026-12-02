.. _replace-self-managed-config-server:

# Replace a Self-Managed Config Server

> **Note:** 

   The following procedure applies to {+latest-lts-version+} config 
   servers. For earlier versions of MongoDB, refer to the corresponding 
   version of the MongoDB Manual.

## Overview

If the config server replica set becomes read only, i.e. does not
have a primary, the sharded cluster cannot support operations that change
the cluster metadata, such as chunk splits and migrations. Although no
chunks can be split or migrated, applications will be able to write data
to the sharded cluster.

If one of the config servers is unavailable or inoperable, repair or
replace it as soon as possible. The following procedure replaces a member
of a `config server replica set` with a new
member.

The tutorial is specific to MongoDB {+latest-lts-version+}. For earlier 
versions of MongoDB, refer to the corresponding version of the MongoDB
Manual.

## Considerations

The following restrictions apply to a replica set configuration when used
for config servers:

- Must have zero `arbiters`.

- Must have no :doc:`delayed members
  </core/replica-set-delayed-member>`.

- Must build indexes (i.e. no member should have
  :rsconf:`members[n].buildIndexes` setting set to false).

## Procedure
