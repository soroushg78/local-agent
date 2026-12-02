====================================

# sh.addShardToZone() (mongosh method)

## Definition

.. method:: sh.addShardToZone(shard, zone)

   Associates a shard with a :term:`zone`. MongoDB associates this shard
   with the given zone. Chunks that are covered by the zone are assigned to
   shards associated with the zone.

   .. |dbcommand| replace:: `addShardToZone` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   This method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80

      * - Parameter

        - Type

        - Description

      * - `shard`

        - string

        - .. _method-addShardToZone-shard:

          The name of the shard to which to associate the :ref:`zone
          <method-addShardToZone-zone>`.

      * - `zone`

        - string

        - .. _method-addShardToZone-zone:

          The name of the zone to associate with the :ref:`shard
          <method-addShardToZone-shard>`.

   Only issue `sh.addShardToZone()` when connected to a
   `~bin.mongos` instance.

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

## Behavior

You can associate a zone with multiple shards, and a shard can associate with
multiple zones.

See the `zone` manual page for more information on zones
in sharded clusters.

### Ranges

MongoDB effectively ignores zones that do not have at least one range of
shard key values associated with it.

To associate a range of shard key values with a zone, use the
`sh.updateZoneKeyRange()` method.

> **Note:** 

   .. include:: /includes/extracts/zoned-sharding-pre-define-zone.rst

## Security

For sharded clusters that enforce :doc:`access control
</tutorial/enable-authentication>`, you must authenticate as a user
whose privileges include either:

- :authaction:`update` on the ``shards`` collection in the ``config``
  database; or, alternatively,

- :authaction:`enableSharding` on the :ref:`cluster
  <resource-specific-collection>` resource.

The :authrole:`clusterAdmin` or :authrole:`clusterManager` built-in roles have
the appropriate permissions for issuing `sh.addShardToZone()`. See the
`Role-Based Access Control` manual page for more
information.

## Example

The following example adds three zones, ``NYC``, ``LAX``, and ``NRT``,
associating each to a shard:

```javascript
sh.addShardToZone("shard0000", "JFK")
sh.addShardToZone("shard0001", "LAX")
sh.addShardToZone("shard0002", "NRT")
```

A shard can associate with multiple zones. The following example associates
``LGA`` to ``shard0000``:

```javascript
sh.addShardToZone("shard0000", "LGA")
```

``shard0000`` associates with both the ``LGA`` zone and the ``JFK`` zone. In a
balanced cluster, MongoDB routes reads and writes covered by either zone to
``shard0000``.

.. seealso::

   - `sh.updateZoneKeyRange()`
   - `sh.removeShardFromZone()`
