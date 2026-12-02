=====================================

# sh.shardCollection() (mongosh method)

## Definition

.. method:: sh.shardCollection(namespace, key, unique, options)

   .. |command| replace:: `sh.shardCollection`

   Shards a collection using the ``key`` as a the :term:`shard key`.
   The shard key determines how MongoDB distributes the collection's
   documents among the shards.

   .. note::

      .. versionchanged:: 6.0

      Starting in MongoDB 6.0, sharding a collection does **not** require you to
      first run the `sh.enableSharding` method to configure the database.

   .. |dbcommand| replace:: `shardCollection` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   `sh.shardCollection()` takes the following
   arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The :term:`namespace` of the collection to shard in the form
          ``"<database>.<collection>"``.

      * - ``key``
   
        - document
   
        - The document that specifies the field or fields to use as the
          `shard key`. 
          
          ``{ <field1>: <1|"hashed">, ... }``

          Set the field value to either:
          
          - ``1`` for `range-based sharding`
          
          - ``"hashed"`` to specify a
            `hashed shard key`.
          
          `shard key` must be
          supported by an index. Unless the collection is empty, the
          index must exist prior to the `shardCollection`
          command. If the collection is empty, MongoDB creates the
          index prior to sharding the collection if the index that can
          support the shard key does not already exist.
          
          See also `sharding-shard-key-indexes`
          
          
   
      * - ``unique``
   
        - boolean
   
        - Optional. Specify ``true`` to ensure that the underlying index
          enforces a unique constraint. Defaults to ``false``. 

          You cannot specify ``true`` when using :ref:`hashed shard keys 
          <sharding-hashed>`.

          For `Legacy mongo Shell`, you must explicitly
          specify the value for ``unique`` if you specify the
          ``options`` document. `~bin.mongosh` doesn't require
          ``unique`` when you specify the ``options`` document.
   
      * - ``options``
   
        - document
   
        - Optional. A document containing optional fields, including
          ``collation``.

   The ``options`` argument supports the following options:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``collation``
   
        - document
   
        - Optional. If the collection specified to ``shardCollection``
          has a default `collation`, you *must* include 
          a collation document with``{ locale : "simple" }``, or the 
          ``shardCollection`` command fails. At least one of the indexes
          whose fields support the shard key pattern must have the simple
          collation.

      * - :ref:`presplitHashedZones 
          <method-shard-collection-presplitHashedZones>`

        - boolean

        - .. _method-shard-collection-presplitHashedZones:
        
          Optional. Specify ``true`` to perform initial chunk creation
          and distribution for an empty or non-existing collection based
          on the defined zones and zone ranges for the collection. For
          `hashed sharding` only.

          ``shardCollection()`` with ``presplitHashedZones: true`` returns
          an error if any of the following are true:

          - The shard key does not contain a hashed field 
            (i.e. is not a :ref:`single field hashed index 
            <index-hashed-index>` or :ref:`compound hashed index
            <index-type-compound-hashed>`).

          - The collection has no defined zones or zone ranges.

          - The defined zone ranges do not meet the 
            :ref:`requirements 
            <updateZoneKeyRange-method-init-chunk-distribution>`.

      * - `timeseries`

        - document

        - .. _method-shard-collection-timeseries:

          .. include:: /includes/time-series/fact-timeseries-param-desc.rst
          
          For detailed syntax, see
          `method-sharded-time-series-collection-options`.

.. _method-sharded-time-series-collection-options:

### Time Series Options

.. versionadded:: 5.1

To create a new :ref:`time series collection
<manual-timeseries-collection>` that is sharded, specify the
`timeseries` option to
`sh.shardCollection()`.

The `timeseries` option takes
the following fields:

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

### Shard Keys

While you can `change your shard key`
later, it is important to carefully consider your shard key choice to
avoid scalability and perfomance issues.

### Shard Keys on Time Series Collections

When sharding time series collections, you can only specify
the following fields in the shard key:

- The ``metaField``
- Sub-fields of ``metaField``
- The ``timeField``

You may specify combinations of these fields in the shard key. No other
fields, including ``_id``, are allowed in the shard key pattern.

When you specify the shard key:

- ``metaField`` can be either a:

  - `Hashed shard key`
  - `Ranged shard key`

- ``timeField`` must be:

  - A `ranged shard key`
  - At the end of the shard key pattern

> **Note:** 

   Avoid specifying **only** the ``timeField`` as the shard key. Since
   the ``timeField`` :ref:`increases monotonically
   <shard-key-monotonic>`, it may result in all writes appearing on a
   single chunk within the cluster. Ideally, data is evenly distributed
   across chunks.

   To learn how to best choose a shard key, see:

   - `sharding-shard-key-requirements`
   - `MongoDB Blog: On Selecting a Shard Key for MongoDB
     <https://www.mongodb.com/blog/post/on-selecting-a-shard-key-for-mongodb>`__.

.. seealso::

  - `sharding-shard-key`
  - `sharding-shard-key-selection`

### Hashed Shard Keys

`Hashed shard keys` use a
`hashed index` or  a
`compound hashed index`
as the shard key.

Use the form ``field: "hashed"`` to specify a hashed shard key field.

> **Note:** 
   
   If chunk migrations are in progress while creating a hashed
   shard key collection, the initial chunk distribution may be
   uneven until the balancer automatically balances the
   collection.

.. seealso::

   `/core/hashed-sharding`

.. _sh.shardCollection-zones:

### Zone Sharding and Initial Chunk Distribution

To shard a collection using a :ref:`compound hashed index
<index-type-compound-hashed>`, see
`sh.shardCollection-zones-compound-hashed`.

.. _sh.shardCollection-zones-compound-hashed:

### Initial Chunk Distribution with Compound Hashed Indexes

See `pre-define-zone-range-hashed-example` for an example.

.. seealso::

   `initial-ranges`
 

### Uniqueness

If specifying ``unique: true``:

See also :ref:`Sharded Collection and Unique Indexes
<sharding-shard-key-unique>`

### Collation

If the collection has a default `collation`,
the |command| command must include a ``collation`` parameter with the
value ``{ locale: "simple" }``. For non-empty collections with a
default collation, you must have at least one index with the simple
collation whose fields support the shard key pattern.

You do not need to specify the ``collation`` option for collections
without a collation. If you do specify the collation option for
a collection with no collation, it will have no effect.

### Write Concern

### Reshard to Balance

## Examples

### Simple Usage

Given a collection named ``people`` in a database named ``records``,
the following command shards the collection by the
``zipcode`` field:

```javascript
sh.shardCollection("records.people", { zipcode: 1 } )
```

### Usage with Options

The ``phonebook`` database has a collection ``contacts`` with no
default `collation`. The 
following example uses
`sh.shardCollection()` to shard the ``phonebook.contacts`` with:

- a `hashed shard key` on the
  ``last_name`` field,
- ``5`` initial chunks, and
- a collation of ``simple``. 

```javascript
sh.shardCollection(
  "phonebook.contacts",
  { last_name: "hashed" },
  false,
  {
    collation: { locale: "simple" }
  }
)
```

.. seealso::

   - `refineCollectionShardKey`
   - `sh.balancerCollectionStatus()`
   - `shardCollection`
   - `/sharding`
