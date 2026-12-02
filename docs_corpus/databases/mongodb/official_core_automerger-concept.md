.. _automerger-concept:

# The {+auto-merge-upper+}

Starting in MongoDB 7.0, the balancer can automatically merge chunks
that meet the `mergeability requirements`.

## Behavior

The {+auto-merge-upper+} runs in the background as part of balancing
operations. For most use cases, the default settings perform well. For 
details on which settings to customize for your deployment, see 
`{+auto-merge-upper+} Policy`.

When the {+auto-merge-upper+} runs, it squashes together all sequences
of mergeable chunks for each shard of each collection.

### {+auto-merge-upper+} Policy

.. _automerge-policy-settings:

Unless explicitly disabled, the {+auto-merge-upper+} starts the first 
time the balancer is enabled and pauses for the next 
:parameter:`autoMergerIntervalSecs` after the routine drains.

When {+auto-merge-upper+} is enabled, {+auto-merge-action+} happens 
every :parameter:`autoMergerIntervalSecs` seconds.

For a given collection, {+auto-merge-upper+} guarantees that subsequent 
merges are delayed at least the amount specified by 
:parameter:`autoMergerThrottlingMS`.

If a `balancing window` is 
set, {+auto-merge-upper+} only runs during the window.

### Balancing Settings Precedence

{+auto-merge-action-upper+} happens as part of balancing operations. 
In order to decide if and when to execute {+auto-merge-lower-plural+}, 
the settings are taken into account in this order:

#. Global `balancing settings`
#. Per-collection balancing settings (configured by `configureCollectionBalancing`)
#. Global `{+auto-merge-upper+} settings`
#. Per-collection {+auto-merge-upper+} settings (configured by `configureCollectionBalancing`)

## Details

.. _mergeability-concept:

``mergeAllChunksOnShard`` finds and merges all mergeable chunks for a 
collection on the same shard. Two or more contiguous chunks in the same 
collection are **mergeable** when they meet all of these conditions: 

- They are owned by the same shard.
- They are not `jumbo` chunks. ``jumbo`` chunks are 
  not mergeable because they cannot participate in migrations.
- Their history can be purged safely, without breaking transactions and 
  snapshot reads:

  - The last migration involving the chunk happened at least as many
    seconds ago as the value of 
    :parameter:`minSnapshotHistoryWindowInSeconds`.
  - The last migration involving the chunk happened at least as many 
    seconds ago as the value of 
    :parameter:`transactionLifetimeLimitSeconds`.

## Example

This example assumes that history is empty for all chunks and all chunks 
are non-jumbo. Since both conditions are true, all contiguous intervals 
on the same shard are `mergeable`.

## Setup

These chunks belong to a collection named ``coll`` with shard key ``x``.
There are nine chunks in total.

## Steps

.. procedure::
   :style: normal

   .. step:: Merge All Mergeable Chunks on Shard0

      .. code-block:: javascript
  
         db.adminCommand( { mergeAllChunksOnShard: "db.coll", shard: "Shard0" } )

      This command merges the contiguous sequences of chunks:

      - A-B-C-D
      - G-H

   .. step:: Merge All Mergeable Chunks on Shard1
   
      .. code-block:: javascript

         db.adminCommand( { mergeAllChunksOnShard: "db.coll", shard: "Shard1" } )

      This command merges the contiguous sequences of chunks E-F.

## Result

After these commands have completed, the contiguous chunks have been 
merged. There are four total chunks instead of the original nine.
