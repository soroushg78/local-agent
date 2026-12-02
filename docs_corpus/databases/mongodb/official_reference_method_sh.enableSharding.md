====================================

# sh.enableSharding() (mongosh method)

## Definition

.. method:: sh.enableSharding(database, primaryShard)

   .. note::

      .. versionchanged:: 6.0

      Starting in MongoDB 6.0, this method is **not** required to
      `shard` a collection.

   Explicitly creates a database.  Use the `~bin.mongosh` method
   `sh.shardCollection()` to shard collections on the database.
   The `~bin.mongosh` method `sh.enableSharding()` wraps the
   `enableSharding` command.

   .. |dbcommand| replace:: `enableSharding` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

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

## Syntax

The `sh.enableSharding` has the following form:

```javascript
sh.enableSharding( 
   <database>,
   <primary shard>  // Optional. 
)
```

### Parameter

The `sh.enableSharding()` method takes the following parameter:

## Behavior

### Write Concern

### Primary Shard

In general, you should not need to specify the :ref:`primaryShard
<method-enableSharding-primaryShard>` in the command. Instead, allow the
balancer to select the primary shard. 

However, if you do specify the :ref:`primary shard
<method-enableSharding-primaryShard>` for a database and the database
is already enabled for sharding with a different primary shard, the
operation returns an error and the primary shard for the database
remains as before. To change the primary shard for a database, use the
`movePrimary` command instead.

## Example

The following example, run from a `~bin.mongos`, explicitly
creates the ``shardTest`` database:

```javascript
sh.enableSharding("shardTest")
```

To verify, run `sh.status()`.

.. seealso::

   - `sh.shardCollection()`
   - `/tutorial/deploy-shard-cluster`
