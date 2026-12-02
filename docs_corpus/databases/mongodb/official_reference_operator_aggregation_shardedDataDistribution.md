============================================

# $shardedDataDistribution (aggregation stage)

## Definition

.. pipeline:: $shardedDataDistribution

   .. versionadded:: 6.0.3

   Returns information on the distribution of data in sharded collections. 

   .. note:: 

      This aggregation stage is only available on :program:`mongos`.

   This aggregation stage must be run on the ``admin`` database.  The user must
   have the :authaction:`shardedDataDistribution` privilege action.

## Syntax

The ``shardedDataDistribution`` stage has the following syntax: 

```javascript
db.aggregate( [
   { $shardedDataDistribution: { } }
] )
```

## Output Fields

The ``$shardedDataDistribution`` stage outputs an array of documents
for each sharded collection in the database.  These documents contain the
following fields:

Starting in MongoDB 8.0, ``$shardedDataDistribution`` only returns
output for a collection's :term:`primary shard` if the primary shard
has :term:`chunks <chunk>` or :term:`orphaned documents <orphaned
document>`.

## Behavior

.. |cmd| replace:: ``$shardedDataDistribution``
.. |opt| replace:: size and count

After an unclean shutdown of a `~bin.mongod` using the :doc:`Wired Tiger
</core/wiredtiger>` storage engine, |opt| statistics reported by
|cmd| may be inaccurate.

The amount of drift depends on the number of insert, update, or delete
operations performed between the last :ref:`checkpoint
<storage-wiredtiger-checkpoints>` and the unclean shutdown. Checkpoints
usually occur every 60 seconds. However, `~bin.mongod` instances running
with non-default :option:`--syncdelay <mongod --syncdelay>` settings may have more or less frequent
checkpoints.

Run `validate` on each collection on the `~bin.mongod`
to restore statistics after an unclean shutdown.

After an unclean shutdown:

- `validate` updates the :ref:`count statistic
  <collstat-count>` in the `collStats` :ref:`output
  <collStats-output>` with the latest value.

- Other statistics like the number of documents inserted or removed in
  the `collStats` `output` are
  estimates.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      Return All Sharded Data Distibution Metrics

      To return all sharded data distribution metrics, run the following:

      .. code-block:: javascript

         db.aggregate([
            { $shardedDataDistribution: { } }
         ])

      Example output:

      .. include:: /includes/shardedDataDistribution-output-example.rst

      Return Metrics for a Specific Shard

      To return sharded data distribution metrics for a specific shard,
      run the following:

      .. code-block:: javascript

         db.aggregate([ 
            { $shardedDataDistribution: { } },
            { $match: {  "shards.shardName": "<name of the shard>" } }
         ])

      Return Metrics for a Namespace

      To return sharded data distribution data for a namespace, run the
      following:

      .. code-block:: javascript

         db.aggregate([ 
            { $shardedDataDistribution: { } }, 
            { $match: {  "ns": "<database>.<collection>" } }
         ])

      .. _shardedDataDistribution-no-orphaned-docs:

      Confirm No Orphaned Documents Remain

      .. include:: /includes/shardedDataDistribution-orphaned-docs.rst

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$shardedDataDistribution``

         .. replacement:: stage-specific-info

            Return All Sharded Data Distribution Metrics

         .. replacement:: method-description

            returns information about the distribution of data in sharded
            collections

         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start shardedDataDistribution
         :end-before: //end shardedDataDistribution
         :language: javascript
         :dedent: 2

      Return Metrics for a Specific Shard
      
      The following example returns information about the distribution of data
      for a specific shard:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start sDName
         :end-before: //end sDName
         :language: javascript
         :dedent: 2

      Return Metrics for a Namespace
      
      The following example returns information about the distribution of data
      for a specific namespace:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start sDNamespace
         :end-before: //end sDNamespace
         :language: javascript
         :dedent: 2
