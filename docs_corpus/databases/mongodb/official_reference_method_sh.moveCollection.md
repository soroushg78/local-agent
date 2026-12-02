====================================

# sh.moveCollection() (mongosh method)

## Definition

.. method:: sh.moveCollection(namespace, toShard)

   .. |mc| replace:: ``sh.moveCollection()``
   .. |sc| replace:: `sh.shardCollection()`
   .. |rsc| replace:: `sh.reshardCollection()`
   .. include:: /includes/mc-description.rst

   .. |dbcommand| replace:: `moveCollection` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

## Syntax

``sh.moveCollection()`` has the following syntax:

```javascript
sh.moveCollection( "<namespace>", "<toShard>" )
```

> **Note:** 

   Use the `listShards` command to retrieve the ID of the recipient shard.

### Parameters

  
``sh.moveCollection()`` takes the following parameters:

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not available on the Atlas Free and Flex Tier.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. _moveCollection-method-considerations:

## Considerations

- |mc| can only be run on sharded clusters.
- |mc| can only move unsharded collections.
- Only one |mc| operation can run at a time. You cannot run concurrent
  |mc| operations.
- .. include:: /includes/fact-resharding-concurrency.rst
- |mc| has a 5 minute minimum duration.
- :rsconf:`writeConcernMajorityJournalDefault` must be ``true``.
- To move a collection that has a :ref:`uniqueness
  <index-type-unique>` constraint, the new index must satisfy
  the `unique index requirements` for 
  any existing unique indexes.
- If the collection that is being moved uses {+fts+}, its search indexes become
  unavailable after ``moveCollection`` completes. You must manually rebuild
  the search indexes.
- If the collection you're moving is archived in :ref:`Atlas Online 
  Archives <manage-online-archive>`, the online archive files are marked as 
  ``Orphaned`` once the moving operation completes. You can
  :atlas:`create </online-archive/configure-online-archive/>` another
  online archive for the same
  database, collection, and fields as the orphaned archive as long as 
  there is no other archive for that same combination in the ``Active`` state.
- You cannot make topology changes, such as add or remove shard or 
  transition between embedded and dedicated config servers, until
  ``moveCollection`` completes.
- You cannot run the following operations against the collection that 
  is being moved while |mc| is in progress:

  - `collMod`
  - `convertToCapped`
  - `createIndexes`
  - `db.collection.createIndexes()`
  - `drop`
  - `db.collection.drop()`
  - `dropIndexes`
  - `db.collection.dropIndex()`
  - `renameCollection`
  - `db.collection.renameCollection()`

- You cannot run the following operations against the cluster while
  ``moveCollection`` is in progress:

  - `addShard`
  - `removeShard`
  - `db.createCollection()`
  - `dropDatabase`
  - `transitionToDedicatedConfigServer`
  - `transitionFromDedicatedConfigServer`

- Index builds that occur while |mc| is in progress might silently fail.

  - Do not create indexes while |mc| is in progress.

  - Do not call |mc| if there are ongoing index builds.

.. _moveCollection-method-reqs:

## Requirements

Before you move your collection, ensure that you meet the following 
requirements:

- .. include:: /includes/sharding-mc-time.rst

- Your database meets these resource requirements:

  - .. include:: /includes/mc-space-requirements.rst 
  - .. include:: /includes/resharding-mc-io.rst
  - .. include:: /includes/resharding-mc-cpu.rst

> **Note:** 

   These requirements are not enforced by the database. A failure to
   allocate enough resources can result in:

   - the database running out of space and shutting down
   - decreased performance
   - the operation taking longer than expected

   If your application has time periods with less traffic, perform this
   operation on the collection during that time if possible.

## Examples

This example moves an unsharded collection named ``inventory`` on the
``app`` database to the ``shard02`` shard.

```javascript
sh.moveCollection( "app.inventory", "shard02" )
```

To get a list of the available shard IDs, run `sh.status()`.
For details, see `sh.status() Output`.

## Learn More

- `moveCollection`
- `moveable-collections`
