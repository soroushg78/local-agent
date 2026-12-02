.. _back-up-sharded-cluster-metadata:

# Back Up Self-Managed Cluster Metadata

This procedure shuts down the `~bin.mongod` instance of a
`config server` in order to create a
backup of a `sharded cluster's`
metadata. The cluster's config servers store all of the cluster's
metadata, most importantly the mapping from :term:`chunks <chunk>` to
:term:`shards <shard>`.

When you perform this procedure, the cluster remains operational
[#read-only]_.

#. Disable the cluster balancer process temporarily. See
   `sharding-balancing-disable-temporarily` for more information.

#. Shut down one of the config databases.

#. Create a full copy of the data files (i.e. the path specified by
   the :setting:`~storage.dbPath` option for the config instance.)

#. Restart the original configuration server.

#. Re-enable the balancer to allow the cluster to resume normal
   balancing operations. See the
   `sharding-balancing-disable-temporarily` section for more
   information on managing the balancer process.

.. seealso::

   `/core/backups`

.. [#read-only] While one of the three config servers is unavailable,
   the cluster cannot split any chunks nor can it migrate chunks
   between shards. Your application will be able to write data to the
   cluster. See `sharding-config-server` for more information.
