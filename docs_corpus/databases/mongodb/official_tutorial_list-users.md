.. _list-users:

# List Users in Self-Managed Deployments

To list all users, use `~bin.mongosh` to query the
`system.users` collection:

## Before You Begin

Starting in MongoDB 8.0, you can use the 
:authrole:`directShardOperations` role to perform maintenance operations 
that require you to execute commands directly against a shard.

> **Note:** 

   Running commands using the ``directShardOperations`` role can
   cause your cluster to stop working correctly and may cause data
   corruption. Only use the ``directShardOperations`` role for
   maintenance purposes or under the guidance of MongoDB support.
   Stop using the ``directShardOperations`` role when you finish
   performing maintenance operations.

## Steps

```sh
use admin
db.system.users.find()
```

> **Note:** 

   Do not modify the :doc:`system.users
   </reference/system-users-collection>` collection directly. To manage
   users, use the designated :ref:`user management commands
   <user-management-commands>`.

To list all users of a `sharded cluster` that were
created through a `~bin.mongos`, connect to a
`~bin.mongos` and run the preceding command. MongoDB stores
users that are created through a `~bin.mongos` in the ``admin``
database of the :term:`config servers <config server>`.

To list all :ref:`shard local users
<shard-local-users>`, connect to the respective shard directly and run
the preceding command. MongoDB stores *shard local* users in the
``admin`` database of the shard itself. These *shard local* users are
independent from the users added to the sharded cluster through a
`~bin.mongos`. *Shard local* users are local to the shard and
are inaccessible to `~bin.mongos`.
