.. _manual-timeseries-collection-limitations:

# Time Series Collection Limitations

`Time series collections` generally
behave like regular collections with several limitations.

## Unsupported Features

MongoDB does not support the following features with time series collections:

* :atlas:`{+fts+} </atlas-search>`
* `Change streams`
* `{+csfle+}`
* :atlas:`Database Triggers </atlas-ui/triggers/database-triggers>`
* `Schema validation rules`
* `reIndex`

.. sharedinclude:: cet/atlas/asp-limitations.rst

## Aggregation $merge

You cannot use the `$merge` aggregation stage to add data from
another collection to a time series collection. Use the `$out`
aggregation stage to write documents to a time series collection. 

You can use `$merge` to move data from a time series
collection to another collection.

.. _timeseries-limitation-distinct:

## distinct Command

.. composable-tutorial::
   :options: interface, language
   :defaults: mongosh, None

   .. selected-content::
      :selections: mongosh, None

      .. include:: /includes/time-series/timeseries-distinct-command-mongosh.rst
      
   .. selected-content::
      :selections: driver, csharp

      .. include:: /includes/time-series/timeseries-distinct-command-csharp.rst
      
   .. selected-content::
      :selections: driver, python

      .. include:: /includes/time-series/timeseries-distinct-command-python.rst

   .. selected-content::
      :selections: driver, nodejs

      .. include:: /includes/time-series/timeseries-distinct-command-javascript.rst

   .. selected-content::
      :selections: driver, java-sync

      .. include:: /includes/time-series/timeseries-distinct-command-java.rst

## Geospatial Queries

Time series collections only support the `$geoNear`
aggregation stage for sorting :ref:`geospatial data
<geospatial-queries>` from queries against :ref:`2dsphere
<2dsphere-index>` indexes. You can't use `$near` and
`$nearSphere` operators on time series collections.

### $geoNear

You can't use the ``query`` field for ``$geoNear`` on a 
`time series collection`.

You must specify the ``key`` field for ``$geoNear`` on a 
time series collection.

.. _timeseries-limitations-doc-size:

## Document Size

The maximum size for documents within a time series collection is 4 MB.

## Extended Date Range

If your time series collection contains  documents with ``timeField``
timestamps before ``1970-01-01T00:00:00.000Z`` or after
``2038-01-19T03:14:07.000Z``, create an index on the ``timeField`` to
optimize queries.  

.. _timeseries-limitations-updates:

## Updates

Update commands must meet the following requirements:

- You can only match on the ``metaField`` field value.
- You can only modify the ``metaField`` field value.
- Your update document can only contain :ref:`update operator
  <update-operators>` expressions.
- Your update command must not limit the number of documents to be
  updated. Set ``multi: true`` or use the
  `~db.collection.updateMany()` method. 
- Your update command must not set `upsert: true`.

To automatically delete old data, :ref:`set up automatic removal (TTL)
<set-up-automatic-removal>`.

## Indexes

### Default Index

MongoDB does not create an index on the ``_id`` field when you create a time
series collection. This differs from regular collections which have an index on
the ``_id`` field by default. Commands that specify a hint on the ``_id`` field
on time series collections return an error unless you manually create an index
on the ``_id`` field. 

### Hint on "_id_" Index

Starting in MongoDB 8.3, creating an index with the name of ``"_id_"`` or
specifying a hint of ``"_id_"`` on time series collections returns an error. 

.. _timeseries-limitations-secondary-indexes:

### Time Series Secondary Indexes

MongoDB partially supports the following indexes on time series collections:

- You can only create `multikey indexes` on the ``metaField``.
- You can only create `2d indexes` on the ``metaField``. 
- You can only create `sparse indexes` on the ``metaField``.

MongoDB doesn't support the following index types on time series collections:

- `Text indexes`
- `Unique indexes`

If there are :term:`secondary indexes <secondary index>` on :ref:`time
series collections <manual-timeseries-collection>` and you need to
downgrade the feature compatibility version (FCV), you must first drop
any secondary indexes that are incompatible with the downgraded FCV.
For more information, see `setFeatureCompatibilityVersion`.

.. _timeseries-limitations-mixed-schema-index-builds:

### Index Build Failures on Mixed-Schema Data

Time series collections created before MongoDB 5.2 can contain
mixed-schema data: internal buckets in both the old and the new 
storage format. To check for mixed-schema data, run the
`validate` command on each time series collection and 
review the output for ``warnings`` and ``errors``.

If you create an index that includes a measurement field 
(any field other than the ``timeField`` or ``metaField``) on a
collection with mixed-schema data, the index build fails with 
the following error:

```none
Index build on collection '<namespace>' (<uuid>) failed due to the
detection of mixed-schema data in the time-series buckets collection.
Starting as of v5.2, time-series measurement bucketing has been
modified to ensure that newly created time-series buckets do not
contain mixed-schema data. For details, see:
https://www.mongodb.com/docs/manual/core/timeseries/timeseries-limitations/
```

> **Note:** 

   The remediation script modifies the internal ``system.buckets`` 
   collection. Before running it, back up your data and test the procedure 
   in a non-production environment.

First, back up the affected collections. Then, follow the time series 
mixed-schema remediation procedure in the 
`MongoDB support tools repository <https://github.com/mongodb/support-tools/tree/master/timeseries-mixed-schema>`__.

The ``rewrite_timeseries_mixed_schema_buckets.js`` script reinserts the
measurements from each mixed-schema bucket into new buckets. After the script
completes, retry the index build.

## Capped Collections

You cannot create a time series collection as a :ref:`capped collection
<manual-capped-collection>`.

## Modification of Collection Type

You can only set the collection type when you create a collection:

- You cannot convert an existing collection into a time series collection.
- You cannot convert a time series collection into a different collection type.

To move data from an existing collection to a time series collection,
:ref:`migrate data into a time series collection
<migrate-data-into-a-timeseries-collection>`.

## timeField and metaField

Starting in MongoDB 8.3, you cannot create a ``timeField`` that starts with
a ``$`` character.

You can only set a collection's ``timeField`` and ``metaField``
parameters when you create the collection. You cannot modify these
parameters later.

.. _timeseries-limitations-granularity:

## Granularity

### Bucket Size

For any configuration of granularity parameters, the maximum
size of a bucket is 1000 measurements or 125KB of data,
whichever is lower. MongoDB may also enforce a lower maximum size for 
high cardinality data with many unique values, so that the working set 
of buckets fits within the `WiredTiger cache`.

### Modifying Bucket Parameters

Once you set a collection's ``granularity`` or the custom bucketing
parameters ``bucketMaxSpanSeconds`` and ``bucketRoundingSeconds``, you
can increase the time span covered by a bucket, but not decrease it.
Use the `collMod` command to modify the parameters.

For more information on modifying time series intervals, see 
`Change Time Series Granularity`.

> **Note:** 

   ``bucketMaxSpanSeconds`` and ``bucketRoundingSeconds`` must be
   equal. If you modify one parameter, you must also set the other to
   the same value.

.. _time-series-limitations-sharding:

## Sharding

Time series collections are subject to several sharding limitations. 

### Sharding Administration Commands

You cannot run sharding administration commands on sharded time series 
collections. 

### Shard Key Fields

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

> **Note:** 

   Starting in MongoDB 8.0, shard keys containing the ``timeField`` are 
   deprecated for time series collections.

### Resharding

Starting in MongoDB 8.0.10, you can reshard a time series collection. All
shards in the time series collection must run version 8.0.10 or later to
reshard. 

For more information, see `sharding-resharding`. 

### Zone Sharding

## Transactions

You cannot write to time series collections in :ref:`transactions
<transactions>`.

> **Note:** 

   MongoDB supports reads from time series collections in transactions.

## Snapshot Isolation

Read operations on time series collections with read concern
``"snapshot"`` guarantee snapshot isolation only in the absence of
concurrent drop or rename operations on collections in the read
operation. Re-creating a time series collection on the same namespace
with different granularity setting does not yield full snapshot
isolation.
