.. _replica-set-read-preference-behavior:

# Server Selection Algorithm

MongoDB drivers use a Server Selection algorithm to choose which
replica set member to use or, when connected to multiple
`~bin.mongos` instances, which `~bin.mongos` instance to use.

Server selection occurs once per operation.

> **Note:** 

   .. include:: /includes/extracts/transactions-read-pref.rst

.. _replica-set-read-preference-behavior-ping-time:
.. _replica-set-read-preference-behavior-nearest:
.. _replica-set-read-preference-behavior-member-selection:

## Read Preference for Replica Sets

Server selection occurs once per operation and is governed by the
`read preference` and ``localThresholdMS``
settings to determine member eligibility for reads. The read preference
is re-evaluated for each operation.

.. _replica-set-read-preference-behavior-sharding:
.. _replica-set-read-preference-behavior-mongos:

## Read Preference for Sharded Clusters

.. _read-preference-mechanics-multiple-mongos:

### Load Balancing

If there is more than one `~bin.mongos` instance in the connection
seed list, the driver determines which `~bin.mongos` is the
"closest" (that is, the member with the lowest average network
round-trip-time) and calculates the latency window by adding the
average round-trip-time of this "closest" `~bin.mongos` instance
and the ``localThresholdMS``. The driver load balances randomly
across the `~bin.mongos` instances that fall within the latency
window.

> **Note:** 

   ``localThresholdMS`` biases server selection toward
   lower-latency local targets. The setting can't remove the
   cross-region network topology that a single private endpoint
   creates or guarantee all connections remain in the local
   region. In this configuration, a client can still connect
   through a `~bin.mongos` in another region.

.. _read-preference-mechanics-sharded-cluster:

### Read Preference and Shards

For sharded clusters that have replica set shards, `~bin.mongos`
applies the read preference when reading from the shards. Server
selection is governed by the :doc:`read preference
</core/read-preference>` and :setting:`replication.localPingThresholdMs`
settings. The read preference is re-evaluated for each operation.

.. [#default-threshold]  The default threshold value is 15 milliseconds.
