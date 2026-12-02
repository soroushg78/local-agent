.. _change-a-shard-key:

# Change a Shard Key

The ideal shard key allows MongoDB to distribute documents evenly
throughout the cluster while facilitating common query patterns. A
suboptimal shard key can lead to uneven data distribution and the
following problems:

- `Jumbo chunks`
- :ref:`Uneven load distribution
  <sharding-troubleshooting-monotonicity>`
- :ref:`Decreased query performance over time
  <sharding-troubleshooting-scatter-gather>`

To address these issues, MongoDB allows you to change your shard key:

- You can `refine a shard key` by adding a suffix 
  field or fields to the existing shard key.
- You can change a collection's shard key entirely and :ref:`reshard a collection 
  <sharding-resharding>`.

Data distribution fixes are most effective when you 
reshard a collection. If you want to improve data distribution and your
cluster meets the `criteria to reshard`,
you should reshard the collection instead of refining the shard key. If
your cluster doesn't meet the criteria to reshard, you should 
refine the shard key.

For more information on common performance and scaling issues and advice
on how to fix them, read `shardkey-troubleshoot-shard-keys`.

.. toctree::
   :titlesonly:

   Refine a Shard Key </core/sharding-refine-a-shard-key.txt>
   Reshard a Collection </core/sharding-reshard-a-collection.txt>
