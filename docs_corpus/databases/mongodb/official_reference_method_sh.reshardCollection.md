=======================================

# sh.reshardCollection() (mongosh method)

## Definition

.. method:: sh.reshardCollection(namespace, key, unique, options)

   The `sh.reshardCollection()` method changes the shard key for
   a collection and changes the distribution of your data.

   Before you reshard a collection, read the the :ref:`reshard
   requirements <reshard-requirements>` and :ref:`reshard limitations
   <resharding-limitations>`.

   .. |dbcommand| replace:: `reshardCollection` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   ``sh.reshardCollection()`` takes the following fields:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80

      * - Field
        - Type
        - Description

      * - ``namespace``
        - string
        - The :term:`namespace` of the collection to shard in the form
          ``"<database>.<collection>"``.

      * - ``key``
        - document
        - The document that specifies the new field or fields to use as the
          `shard key`.

          ``{ <field1>: <1|"hashed">, ... }``

          Set the field values to either:

          - ``1`` for `range-based sharding`
          - ``"hashed"`` to specify a
            `hashed shard key`.

          See also `sharding-shard-key-indexes`

      * - ``unique``
        - boolean
        - Optional. Specify whether there is a :ref:`uniqueness
          <index-type-unique>` constraint on the shard key. Only
          ``false`` is supported. Defaults to ``false``.

          ``unique: false`` doesn't remove existing uniqueness
          constraints. A unique index that exists on the collection
          before you reshard remains unique after the resharding
          operation completes. The new shard key must satisfy the
          :ref:`unique index requirements
          <sharding-shard-key-unique>` for any existing unique
          indexes.

      * - ``options``
        - document
        - Optional. A document containing optional fields, including
          ``numInitialChunks``, ``numSamplesPerChunk``, ``collation``,
          ``zones``, and ``forceRedistribution``.

   The ``options`` field supports the following fields:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80

      * - Field
        - Type
        - Description

      * - ``numInitialChunks``
        - integer
        - Optional. Specifies the initial number of chunks to create
          across all shards in the cluster when resharding a collection.
          The default value is ``90``. MongoDB will then create and balance 
          chunks across the cluster. The ``numInitialChunks`` must result 
          in less than ``8192`` per shard.
 
          .. include:: /includes/initial-chunks-recommendation.rst

          .. include:: /includes/fact-resharding-if-key-is-hashed.rst

      * - ``numSamplesPerChunk``
        - integer
        - .. include:: /includes/fact-numSamplesPerChunk-desc.rst

      * - ``collation``
        - document
        - Optional. If the collection specified to ``reshardCollection``
          has a default `collation`, you *must* include a 
          collation document with ``{ locale : "simple" }``, or the 
          ``reshardCollection`` command fails.

      * - ``zones``
        - array
        - Optional. Specifies the zones for the collection.
          
          To maintain or add `zones`,
          specify the zones for your collection in an array:

          .. code-block:: javascript
              :copyable: false

              [
                {s
                    min: <document with same shape as shardkey>,
                    max: <document with same shape as shardkey>,
                    zone: <string> | null
                },
                ...
              ]

      * - ``forceRedistribution``
        - boolean
        - .. _forceRedistribution-option:
          
          .. include:: /includes/fact-forceRedistribution-desc.rst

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

## Considerations

Index builds that occur during resharding might silently
fail.

- Do not create indexes during the resharding process.

- Do not start the resharding process if there are ongoing index builds.

If the collection you're resharding uses :atlas:`{+fts+}
</atlas-search>`, the search index becomes unavailable when the
resharding operation completes. You need to manually rebuild the
search index once the resharding operation completes.

### Reshard Limitations

.. Limitations on resharding/rewriting collections

- .. include:: /includes/fact-resharding-concurrency.rst

- If the collection uses `Atlas Search`, the
  search index becomes unavailable after the operation
  completes. To restore it, manually rebuild the search index.

- Collections that use queryable encryption are not supported.

.. _resharding-process-details:

## Resharding Process

In a collection resharding operation, a shard can be a:

- **donor**, which currently stores :term:`chunks <chunk>` for the
  sharded collection.
- **recipient**, which stores new chunks for the sharded collection
  based on the :term:`shard keys <shard key>` and :ref:`zones
  <zone-sharding>`.

A shard can be donor and a recipient at the same time.

The config server primary is always the resharding coordinator and
starts each phase of the resharding operation.

### Initialization Phase

During the initialization phase, the resharding coordinator determines
the new data distribution for the sharded collection.

### Clone Phase

During the clone phase:

#. Each recipient shard creates a temporary, empty sharded collection
   with the same collection options as the donor sharded collection.
   The recipient shards do not create any indexes except ``_id``
   until the index phase.

#. Each recipient shard clones collection data from the donor shards
   and writes the cloned data to its temporary collection, which
   contains all documents that the recipient shard owns under the
   new shard key.

### Index Phase

During the index phase, each recipient shard builds the necessary new indexes. These include
all existing indexes on the sharded collection and an index compatible
with the new shard key pattern if such an index doesn't already exist on
the sharded collection.

### Apply and Catch-up Phase

.. versionchanged:: 8.2

During the apply and catch-up phase:

- Each recipient shard begins applying oplog entries that were written
  to the the corresponding donor shard after the recipient cloned the data. 
- When the estimate for the time remaining to complete the resharding
  operation is under **500 ms**, the donor shard blocks
  writes on the source collection.

> **Note:** 

   If required, you can manually force the resharding operation to
   complete by issuing the `sh.commitReshardCollection()`
   method. This is useful if the current time estimate to complete the
   resharding operation is an acceptable duration for your collection
   to block writes. The `sh.commitReshardCollection()` method
   blocks writes early and forces the resharding operation to
   complete. During the time period where writes are blocked your
   application experiences an increase in latency.

.. _resharding-commit-phase-method:

### Commit Phase

During the commit phase: 

- The resharding coordinator waits for all shards to reach strict consistency,
  then commits the resharding operation.
- The resharding coordinator instructs each donor and recipient shard
  primary, independently, to rename the temporary sharded collection.
  The temporary collection becomes the new resharded collection.
- Each donor shard drops the old sharded collection.

> **Note:** 

   Once the resharding process reaches the commit phase, the process
   cannot be ended with `sh.abortReshardCollection()`.
   

## Examples

### Reshard a Collection

The following example reshards the ``sales.orders`` collection with the
new shard key ``{ order_id: 1 }``:

```javascript
sh.reshardCollection( "sales.orders", { order_id: 1 } )
```

Example output:

```javascript
{
  ok: 1,
  '$clusterTime': {
    clusterTime: Timestamp(1, 1624887954),
    signature: {
      hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
      keyId: 0
    }
  },
  operationTime: Timestamp(1, 1624887947)
}
```

.. _reshardCollection-to-same-key:

### Reshard a Collection to the same Shard Key

In order to reshard to the same shard key, set :ref:`forceRedistribution 
<forceRedistribution-option>` to ``true``. The following example 
reshards the ``sales.orders`` collection to the same shard key
``{ order_id: 1 }`` and redistributes data. 

```javascript
sh.reshardCollection( 
  "sales.orders", 
  { order_id: 1 }, 
  { forceRedistribution: true } 
)
```

Example output:

```javascript
{
  ok: 1,
  '$clusterTime': {
    clusterTime: Timestamp({ t: 1733502241, i: 20 }),
    signature: {
      hash: Binary.createFromBase64('AAAAAAAAAAAAAAAAAAAAAAAAAAA=', 0),
      keyId: Long('0')
    }
  },
  operationTime: Timestamp({ t: 1733502241, i: 20 })
}
```

For details, see `resharding-a-collection-back-to-same-key`.

### Reshard a Collection with Zones

Reshard a collection with zones when you need to adjust the distribution 
of data across the shards in your cluster to meet changing requirements or 
to improve performance. 

In the following example, the ``test.scores`` collection resides on ``shard0`` 
and ``shard1``. The current shard key is ``{ _id: 1}``. 

.. procedure::
   :style: normal

   .. step:: Add shards to a new zone

      In this example, this zone is called ``NewZone``.

      .. code-block:: javascript

         sh.addShardToZone( "shard2", "NewZone" )
         sh.addShardToZone( "shard3", "NewZone" )

   .. step:: Run ``sh.reshardCollection`` with the new zone information

      .. code-block:: javascript

         sh.reshardCollection(
           "test.scores", 
           { "studentId": 1, "testId": 1}, 
           { zones: [ {
             min: { "studentId": MinKey(), "testId": MinKey() },
             max: { "studentId": MaxKey(), "testId": MaxKey() },
             zone: "NewZone" }
             ]
         } )

      The resharding operation adds the shards in zone ``NewZone`` as recipients. 
      The database primary shard is added as a recipient as a backstop for any
      missing ranges in the zone definition. If there are no missing ranges, the 
      collection is cloned on shards in the "NewZone", such as ``shard2`` and 
      ``shard3`` in this example. ``sh.reshardCollection`` returns the following:

      .. code-block:: javascript
         :copyable: false 

         {
            ok: 1,
            '$clusterTime': {
            clusterTime: Timestamp( { t: 1699484530, i: 54 } ),
            signature: {
            hash: Binary.createFromBase64( "90ApBDrSSi4XnCpV3OWIH4OGO0Y=", 0 ),
            keyId: Long( "7296989036055363606" )
            } },
            operationTime: Timestamp( { t: 1699484530, i: 54 } )
         }

## Learn More

- `sharding-resharding`
