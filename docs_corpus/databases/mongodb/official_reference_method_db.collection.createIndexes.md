==============================================

# db.collection.createIndexes() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/indexes/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/indexes/
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/work-with-indexes/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/indexes/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/indexes/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-createIndexes/
      :id: php
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/manage-collection-indexes/
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/indexes/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/indexes/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://motor.readthedocs.io/en/stable/api-tornado/motor_collection.html#motor.motor_tornado.MotorCollection.create_indexes
      :id: motor

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/work-with-indexes/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/indexes/
      :id: rust

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/indexes/
      :id: mongoid
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/tutorials/indexes/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/tutorial/#create-indexes
      :id: cpp

   .. wayfinding-option:: https://mongodb.github.io/mongo-swift-driver/docs/current/MongoSwift/Structs/MongoCollection.html#/s:10MongoSwift0A10CollectionV13createIndexes_7options7sessionSaySSGSayAA10IndexModelVG_AA06CreateH7OptionsVSgAA13ClientSessionCSgtYaKF
      :id: swift

## Definition

.. method:: db.collection.createIndexes( [ keyPatterns ], options, commitQuorum )

   Creates one or more indexes on a collection.

### Parameters

`db.collection.createIndexes()` takes the following parameters:

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

### Stable API

When using `Stable API` V1, all
`createIndexes` fields are available with the
following exceptions:

- The following fields in the |paramName| are not available in
  Stable API V1:

  - ``background``
  - ``bucketSize``
  - ``sparse``
  - ``storageEngine``

- `Text` indexes are not available in
  Stable API V1.

- The above unsupported index types are ignored by the
  `query planner` in
  `strict mode`. For example,
  attempting to use a ``sparse`` index with `cursor.hint()`
  results in the following ``BadValue`` error:

  .. code-block::
     :copyable: false

     planner returned error :: caused by :: hint provided does not
     correspond to an existing index

.. |paramName| replace:: ``options`` document

.. _createIndexes-method-options:

## Options

The ``options`` document contains a set of options that control the
creation of the indexes. Different index types can have additional
options specific for that type.

Multiple index options can be specified in the same document. However,
if you specify multiple option documents the `db.collection.createIndexes()`
operation fails.

> **Note:** 

   When you specify options to
   `db.collection.createIndexes()`, the options apply to
   *all* of the specified indexes. For example, if you specify a
   collation option, all of the created indexes will include that
   collation.
   
   `db.collection.createIndexes()` will return an error if you
   attempt to create indexes with incompatible options or too many
   arguments. Refer to the option descriptions for more information.

### Options for All Index Types

The following options are available for all index types unless
otherwise specified:

.. _create-indexes-collation:

### Options for Collation

### Collation and Index Use

### Options for ``text`` Indexes

The following options are available for `text`
indexes only:

### Options for ``2dsphere`` Indexes

The following option is available for `2dsphere`
indexes only:

### Options for ``2d`` Indexes

The following options are available for ``2d`` indexes
only:

.. _createIndexes-method-wildcard-option:
.. _createIndexes-method-wildcard-behavior:

### Options for ``wildcard`` indexes

The following option is available for
`wildcard` indexes only:

To learn more, see:

- `Wildcard Index Concepts`
- `Wildcard Index Restrictions`

## Behaviors

### Recreating an Existing Index

If you call `db.collection.createIndexes()` for an index or
indexes that already exist, MongoDB does not recreate the existing
index or indexes.

### Index Options

### Non-Collation and Non-Hidden Options

With the exception of the :ref:`collation option
<method-createIndexes-collation-option>`, if you create an index with one
set of index options and then try to recreate the same index but with
different index options, MongoDB will not change the options nor
recreate the index.

The `hidden` option can be changed
without dropping and recreating the index. See
`method-createIndexes-hidden-option`.

To change the other index options, drop the existing index with
`db.collection.dropIndex()` before running
`db.collection.createIndexes()` with the new options.

.. _method-createIndexes-collation-option:

### Collation Option

.. _method-createIndexes-hidden-option:

### Hidden Option

To hide or unhide existing indexes, you can use the following
`~bin.mongosh` methods:

- `db.collection.hideIndex()`

- `db.collection.unhideIndex()`

.. seealso::

   `index-type-hidden`

### Transactions

.. |operation| replace:: `db.collection.createIndexes()`

### Index Builds

.. versionchanged:: 7.1

Starting in MongoDB 7.1, index builds are improved with faster error
reporting and increased failure resilience. You can also set the minimum
available disk space required for index builds using the new
:parameter:`indexBuildMinAvailableDiskSpaceMB` parameter, which stops
index builds if disk space is too low.

The following table compares the index build behavior starting in
MongoDB 7.1 with earlier versions.

  :header-rows: 1
  :widths: 50 50

  * - Behavior Starting in MongoDB 7.1
    - Behavior in Earlier MongoDB Versions

  * - Index errors found during the collection scan phase, except
      duplicate key errors, are returned immediately and then the index
      build stops. Earlier MongoDB versions return errors in the commit
      phase, which occurs near the end of the index build. MongoDB 7.1
      helps you to rapidly diagnose index errors. For example, if an
      incompatible index value format is found, the error is returned to
      you immediately.
    - Index build errors can take a long time to be returned compared to
      MongoDB 7.1 because the errors are returned near the end of the
      index build in the commit phase.

  * - Increased resilience for your deployment. If an index build error
      occurs, a :term:`secondary` member can request that the
      :term:`primary` member stop an index build and the secondary
      member does not crash. A request to stop an index build is not
      always possible: if a member has already voted to commit the
      index, then the secondary cannot request that the index build stop
      and the secondary crashes (similar to MongoDB 7.0 and earlier).
    - An index build error can cause a secondary member to crash.

  * - Improved disk space management for index builds. An index build
      may be automatically stopped if the available disk space is below
      the minimum specified in the
      :parameter:`indexBuildMinAvailableDiskSpaceMB` parameter. If a
      member has already voted to commit the index, then the index build
      is not stopped.
    - An index build is not stopped if there is insufficient available
      disk space.

### Commit Quorum

.. |updateMethod-name| replace:: `~db.collection.createIndexes()`

To set the `commit quorum`, use
|updateMethod-name| to specify the ``commitQuorum`` value.

``commitQuorum`` specifies how many data-bearing voting members, or
which voting members, including the primary, must be prepared to commit
the index build before the primary will execute the commit. The default
commit quorum is ``votingMembers``, which means all data-bearing
members.

## Examples

.. seealso::

   `db.collection.createIndex()` for examples of various index
   specifications.

### Create Indexes Without Options

Consider a ``restaurants`` collection containing documents that
resemble the following:

```javascript
db.restaurants.insertOne ( 
   {
      location: {
         type: "Point",
         coordinates: [-73.856077, 40.848447]
      },
      name: "Morris Park Bake Shop",
      cuisine: "Cafe",
      borough: "Bronx",
   }
)
```

The following example creates two indexes on the ``restaurants``
collection: an ascending index on the ``borough`` field and a
`2dsphere` index on the ``location`` field.

```bash
db.restaurants.createIndexes([{"borough": 1}, {"location": "2dsphere"}])
```

### Create Indexes with Collation Specified

The following example creates two indexes on the ``products``
collection: an ascending index on the ``manufacturer`` field and an
ascending index on the ``category`` field. Both indexes use a :ref:`collation
<create-index-collation>` that specifies the locale ``fr`` and
comparison strength ``2``:

```javascript
db.products.createIndexes( [ { "manufacturer": 1}, { "category": 1 } ],
   { collation: { locale: "fr", strength: 2 } })
```

For queries or sort operations on the indexed keys that uses the same collation
rules, MongoDB can use the index. For details, see `createIndex-collation-index-use`.

.. _createIndexes-method-wildcard-examples:

### Create a Wildcard Index

For complete documentation on Wildcard Indexes, see
`wildcard-index-core`. 

The following lists examples of wildcard index creation:

- `createIndexes-method-onepath`
- `createIndexes-method-allpaths`
- `createIndexes-method-inclusion`
- `createIndexes-method-exclusion`

.. _createIndexes-method-onepath:

### Create a Wildcard Index on a Single Field Path

code-examples/wildcard/specific.fields.insertMany.js
   :language: javascript

The following operation creates a wildcard index on the 
``product_attributes`` field:

```bash
use inventory
db.products_catalog.createIndexes( 
  [ { "product_attributes.$**" : 1 } ] 
)
```

With this wildcard index, MongoDB indexes all scalar values of
``product_attributes``. If the field is a nested document or array, the
wildcard index recurses into the document/array and indexes all scalar
fields in the document/array.

The wildcard index can support arbitrary single-field queries on 
``product_attributes`` or one of its nested fields:

code-examples/wildcard/specific.fields.find.js
   :language: javascript

.. |projection-ref| replace:: `parameter documentation`

> **Note:** 

   The path-specific wildcard index syntax is incompatible with the
   ``wildcardProjection`` option. See the |projection-ref| for more
   information.

.. _createIndexes-method-allpaths:

### Create a Wildcard Index on All Field Paths

code-examples/wildcard/specific.fields.insertMany.js
   :language: javascript

The following operation creates a wildcard index on all scalar fields
(excluding the ``_id`` field):

```bash
use inventory
db.products_catalog.createIndexes( [ { "$**" : 1 } ] )
```

With this wildcard index, MongoDB indexes all scalar fields for each
document in the collection. If a given field is a nested document or
array, the wildcard index recurses into the document/array and indexes
all scalar fields in the document/array.

The created index can support queries on any arbitrary field 
within documents in the collection:

```bash
db.products_catalog.find( { "product_price" : { $lt : 25 } } )
db.products_catalog.find( { "product_attributes.colors" : { $eq: "blue" } } )
```

> **Note:** 

   Wildcard indexes omit the ``_id`` field by default. To include the
   ``_id`` field in the wildcard index, you must explicitly include it
   in the ``wildcardProjection`` document. See |projection-ref| for
   more information.

.. _createIndexes-method-inclusion:

### Create a Wildcard Index on Multiple Specific Field Paths

code-examples/wildcard/specific.fields.insertMany.js
   :language: javascript

The following operation creates a wildcard index and uses
the ``wildcardProjection`` option to include only scalar values of the
``product_attributes.colors`` and ``product_attributes.material``
fields in the index. 

```bash
use inventory
db.products_catalog.createIndexes(
  [ { "$**" : 1 } ],
  {
    "wildcardProjection" : {
      "product_attributes.colors" : 1,
      "product_attributes.material" : 1
    }
  }
)
```

The pattern ``"$**"`` includes all fields in the document. Use the
``wildcardProjection`` field to limit the index to the specified fields.

For complete documentation on ``wildcardProjection``, see 
`createIndex-method-wildcard-option`.

If a field is a nested document or array, the wildcard
index recurses into the document/array and indexes all scalar fields in 
the document/array.

The wildcard index supports queries on any scalar field included in
the ``wildcardProjection``:

code-examples/wildcard/specifc.fields.find.scalar.js
   :language: javascript

> **Note:** 

   .. include:: /includes/extracts/wildcard-index-inclusion-exclusion.rst

.. _createIndexes-method-exclusion:

### Omit Specific Fields from Wildcard Index Coverage

code-examples/wildcard/specific.fields.insertMany.js
   :language: javascript

This example uses a wildcard index and a ``wildcardProjection``
document to index the scalar fields for each document in the collection.
The wildcard index excludes the ``product_attributes.colors`` and
``product_attributes.material`` fields:

```bash
use inventory
db.products_catalog.createIndexes(
  [ { "$**" : 1 } ],
  {
    "wildcardProjection" : {
      "product_attributes.colors" : 0,
      "product_attributes.material" : 0
    }
  }
)
```

The wildcard pattern ``"$**"`` includes all of the fields in the
document. However, the ``wildcardProjection`` field excludes the
specified fields from the index.

For complete documentation on ``wildcardProjection``, see 
`createIndex-method-wildcard-option`.

If a field is a nested document or array, the wildcard
index recurses into the document/array and indexes all scalar fields in 
the document/array.

The index can support queries on any scalar field **except** fields that
are excluded by ``wildcardProjection``:

```bash
db.products_catalog.find( { "product_attributes.maxSize" : { $gt: 25 } } )
db.products_catalog.find( { "product_attributes.washable" : true } )
```

> **Note:** 

   .. include:: /includes/extracts/wildcard-index-inclusion-exclusion.rst

### Create Indexes With Commit Quorum

The following operation creates an index with a :ref:`commit quorum
<createIndexes-method-commitQuorum>` of ``"majority"``:

```javascript
db.getSiblingDB("examples").invoices.createIndexes(
  { "invoices" : 1 },
  { },
  "majority"
)
```

The :term:`primary` marks index build as ready only after a simple
majority of data-bearing voting members "vote" to commit the index
build. For more information on index builds and the voting process, see
`index-operations-replicated-build`.

### Create Multiple Indexes

Create a ``cakeSales`` collection that contains cake sales in the states
of California (``CA``) and Washington (``WA``):

```javascript
db.cakeSales.insertMany( [
   { _id: 0, type: "chocolate", orderDate: new Date("2020-05-18T14:10:30Z"),
     state: "CA", price: 13, quantity: 120 },
   { _id: 1, type: "chocolate", orderDate: new Date("2021-03-20T11:30:05Z"),
     state: "WA", price: 14, quantity: 140 },
   { _id: 2, type: "vanilla", orderDate: new Date("2021-01-11T06:31:15Z"),
     state: "CA", price: 12, quantity: 145 },
   { _id: 3, type: "vanilla", orderDate: new Date("2020-02-08T13:13:23Z"),
     state: "WA", price: 13, quantity: 104 },
   { _id: 4, type: "strawberry", orderDate: new Date("2019-05-18T16:09:01Z"),
     state: "CA", price: 41, quantity: 162 },
   { _id: 5, type: "strawberry", orderDate: new Date("2019-01-08T06:12:03Z"),
     state: "WA", price: 43, quantity: 134 }
] )
```

The following example creates multiple indexes on the ``cakeSales``
collection:

```javascript
db.cakeSales.createIndexes( [
   { "type": 1 },
   { "orderDate": 1 },
   { "state": 1 },
   { "orderDate": 1, "state": -1 }
] )
```

The first three indexes are on single fields and in ascending order
(``1``).

The last index is on ``orderDate`` in ascending order (``1``) and
``state`` in descending order (``-1``).

## Additional Information

For additional information about indexes, refer to:

- The `indexes` section of this manual for full
  documentation of indexes and indexing in MongoDB.

- `db.collection.getIndexes()` to view the specifications of
  existing indexes for a collection.

- `index-feature-text` for details on creating ``text``
  indexes.

- `index-feature-geospatial` for geospatial queries.

- `index-feature-ttl` for expiration of data.
