.. _method-createIndex:

# db.collection.createIndex() (mongosh method)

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

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-createIndex/
      :id: php
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/manage-collection-indexes/
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/indexes/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/indexes/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://motor.readthedocs.io/en/stable/api-tornado/motor_collection.html#motor.motor_tornado.MotorCollection.create_index
      :id: motor

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/work-with-indexes/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/indexes/
      :id: rust

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/indexes/
      :id: mongoid
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/tutorials/indexes/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/indexes/
      :id: cpp

   .. wayfinding-option:: https://mongodb.github.io/mongo-swift-driver/docs/current/MongoSwift/Structs/MongoCollection.html#/s:10MongoSwift0A10CollectionV11createIndex_7options7sessionSSAA0E5ModelV_AA06CreateE7OptionsVSgAA13ClientSessionCSgtYaKF
      :id: swift

## Definition

.. method:: db.collection.createIndex(keys, options, commitQuorum)

   Creates indexes on collections.

## Compatibility

This method is available in deployments hosted in the following 
environments:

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

## Syntax

The `~db.collection.createIndex()` method has the following
form:

includes/driver-examples/mongosh/indexes/create-syntax.js
   :language: javascript
   :copyable: false

### Parameters

The `~db.collection.createIndex()` method takes the following
parameters:

.. _ensureIndex-options:
.. _createIndex-options:

## Options

The ``options`` document contains a set of options that controls the
creation of the index. Different index types can have additional
options specific for that type.

Multiple index options can be specified in the same document. However,
if you specify multiple option documents the `db.collection.createIndex()`
operation fails.

Consider the following `db.collection.createIndex()` operation:

includes/driver-examples/mongosh/indexes/create-example.js
   :language: javascript
   :copyable: false

If the options specification had been split into multiple documents
like this:
``{ unique: true }, { sparse: true, expireAfterSeconds: 3600 }``
the index creation operation would have failed.

### Options for All Index Types

The following options are available for all index types unless
otherwise specified:

.. _create-index-collation:

### Options for Collation

       

.. _createIndex-collation-index-use:

### Collation and Index Use

### Options for ``text`` Indexes

The following options are available for `text`
indexes only:

### Options for ``2dsphere`` Indexes

The following option is available for `2dsphere`
indexes only:

.. _2d-index-options:

### Options for ``2d`` Indexes

The following options are available for `2d` indexes
only:

.. _createIndex-method-wildcard-option:

### Options for ``wildcard`` indexes

`Wildcard indexes` can use the
``wildcardProjection`` option.

To learn more, see:

- `About Wildcard Indexes`
- `Wildcard Index Restrictions`
   
.. _create-index-behaviors:

## Behaviors

### Recreating an Existing Index

If you call `db.collection.createIndex()` for an index that
already exists, MongoDB does not recreate the index.

### Index Options

### Non-Collation and Non-Hidden Options

With the exception of the :ref:`collation option
<method-createIndex-collation-option>`, if you create an index with one
set of index options and then try to recreate the same index but with
different index options, MongoDB will not change the options nor
recreate the index.

The `hidden` option can be changed
without dropping and recreating the index. See
`method-createIndex-hidden-option`.

To change the other index options, drop the existing index with
`db.collection.dropIndex()` before running
`db.collection.createIndex()` with the new options.

.. _method-createIndex-collation-option:

### Collation Option

.. _method-createIndex-hidden-option:

### Hidden Option

To hide or unhide existing indexes, you can use the following
`~bin.mongosh` methods:

- `db.collection.hideIndex()`

- `db.collection.unhideIndex()`

For example,

- To change the ``hidden`` option for an index to ``true``, use the
  `db.collection.hideIndex()` method:

  .. literalinclude:: /code-examples/tested/command-line/mongosh/indexes/hidden/hide/hide.snippet.hide-index.js
     :language: javascript
     :copyable: true
     :category: usage example

- To change the ``hidden`` option for an index to ``false``, use the
  `db.collection.unhideIndex()` method:

  .. literalinclude:: /code-examples/tested/command-line/mongosh/indexes/hidden/unhide/unhide.snippet.unhide-index.js
     :language: javascript
     :copyable: true
     :category: usage example

.. seealso::

   `/core/index-hidden`

### Transactions

.. |operation| replace:: `db.collection.createIndex()`

.. _create-index-builds:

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

.. |updateMethod-name| replace:: `~db.collection.createIndex()`

To set the `commit quorum`, use
|updateMethod-name| to specify the ``commitQuorum`` value.

``commitQuorum`` specifies how many data-bearing voting members, or
which voting members, including the primary, must be prepared to commit
the index build before the primary will execute the commit. The default
commit quorum is ``votingMembers``, which means all data-bearing
members.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

> **Note:** 

   Documents in the ``movies`` collection contain additional fields not 
   shown here.

### Create an Ascending Index on a Single Field

The following example creates an ascending index on the field
``title``.

code-examples/tested/command-line/mongosh/indexes/simple/create-simple-index/create-index.snippet.create-simple-index-movies.js
   :language: javascript
   :category: usage example

If the ``keys`` document specifies more than one field, then
`~db.collection.createIndex()` creates a :term:`compound
index`.

.. _create-index-method-multiple-fields:

### Create an Index on Multiple Fields

The following example creates a compound index on the ``year``, ``runtime``, and
``title`` fields:

code-examples/tested/command-line/mongosh/indexes/compound/create-compound-index/create-index.snippet.create-compound-index-movies.js
   :language: javascript
   :category: usage example  
   
The following example creates a compound index on the ``title`` field
(in ascending order) and the ``runtime`` field (hashed):

code-examples/tested/command-line/mongosh/indexes/compound/create-compound-index-hashed-field/create-index.snippet.create-compound-index-hashed-field.js
   :language: javascript
   :category: usage example

For more information on hashed indexes, see `index-type-hashed`.

### Create Indexes with Collation

Use the following code to create an index on the ``movies`` collection of the
``sample_mflix`` database with the collation locale ``"fr"`` for string 
comparisons:

code-examples/tested/command-line/mongosh/indexes/collation/create-collation-index/create-index.snippet.create-collation-index.js
   :language: javascript
   :category: usage example

The following query, which specifies the same collation as the index,
can use the index:

code-examples/tested/command-line/mongosh/indexes/collation/find-collation-index/find.snippet.find-collation-index.js
   :language: javascript
   :category: usage example

However, the following query operation, which by default uses the
"simple" binary collator, cannot use the index and requires a ``COLLSCAN``.

code-examples/tested/command-line/mongosh/indexes/collation/find-no-collation-index/find.snippet.find-no-collation-index.js
   :language: javascript
   :category: usage example

For a compound index where the index prefix keys are not strings,
arrays, and embedded documents, an operation that specifies a
different collation can still use the index to support comparisons
on the index prefix keys.

For example, you can use the following code to create a compound index on the
``movies`` collection of the ``sample_mflix`` database specifying the 
numeric fields ``year`` and ``metacritic`` and the string field ``title``. 
The index also specifies the collation locale ``"fr"`` for string 
comparisons:

code-examples/tested/command-line/mongosh/indexes/collation/create-collation-compound-index/create-index.snippet.create-collation-compound-index.js
   :language: javascript
   :category: usage example

The following operations, which use ``"simple"`` binary collation
for string comparisons, can use the index:

code-examples/tested/command-line/mongosh/indexes/collation/find-compound-collation-index-year/find.snippet.find-compound-collation-index-year.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/collation/find-compound-collation-index-year-title/find.snippet.find-compound-collation-index-year-title.js
   :language: javascript
   :category: usage example

The following operation, which uses ``"simple"`` binary collation
for string comparisons on the indexed ``title`` field, can use
the index to fulfill only the ``year: 2012`` portion of the query:

code-examples/tested/command-line/mongosh/indexes/collation/find-compound-index-year-partial/find.snippet.find-compound-index-year-partial.js
   :language: javascript
   :category: usage example

To confirm whether a query used an index, run the query with the
`~cursor.explain()` option.

> **Note:** 

   Matches against document keys, including embedded document keys, 
   use simple binary comparison. This means that a query for a key  
   like "type.café" will not match the key "type.cafe", regardless of
   the value you set for the :ref:`strength
   <collation-parameter-strength>` parameter.

.. _createIndex-method-wildcard-examples:
.. _createIndex-method-wildcard-behavior:
.. _createIndex-method-wildcard-onepath:

### Create a Wildcard Index on a Single Field Path

The following operation creates a wildcard index on the 
``awards`` field:

code-examples/tested/command-line/mongosh/indexes/wildcard/create-wildcard/create-wildcard-awards-field/create.snippet.create-wildcard-index.js
   :language: javascript
   :copyable: true
   :category: usage example

With this wildcard index, MongoDB indexes all scalar values of
``awards``. If the field is a nested document or array, the
wildcard index recurses into the document or array and indexes all scalar
fields in the document or array.

The wildcard index can support arbitrary single-field queries on 
``awards`` or one of its nested fields:

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-awards-wins/find.snippet.find-wildcard-awards-wins.js
   :language: javascript
   :copyable: true
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-awards-nominations/find.snippet.find-wildcard-index-awards-nominations.js
   :language: javascript
   :copyable: true
   :category: usage example

.. _createIndex-method-wildcard-allpaths:

### Create a Wildcard Index on All Field Paths

The following operation creates a wildcard index on all scalar fields
(excluding the ``_id`` field):

code-examples/tested/command-line/mongosh/indexes/wildcard/create-wildcard/create-wildcard-all-field-paths/create.snippet.create-wildcard-all-field-paths.js
   :language: javascript
   :copyable: true
   :category: usage example

With this wildcard index, MongoDB indexes all scalar fields for each
document in the collection. If a given field is a nested document or
array, the wildcard index recurses into the document or array and indexes
all scalar fields in the document or array.

The created index can support queries on any arbitrary field within documents in
the collection:

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-runtime/find.snippet.find-wildcard-runtime.js
   :language: javascript
   :copyable: true
   :category: usage example

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-awards-nominations/find.snippet.find-wildcard-index-awards-nominations.js
   :language: javascript
   :copyable: true
   :category: usage example

.. _createIndex-method-wildcard-inclusion:

### Include Specific Fields in Wildcard Index Coverage

The following operation creates a wildcard index and uses
the ``wildcardProjection`` option to include only scalar values of the
``tomatoes.viewer`` and ``tomatoes.critic`` fields in the index. 

code-examples/tested/command-line/mongosh/indexes/wildcard/create-wildcard/create-wildcard-include-specific-fields/create.snippet.create-wildcard-include-specific-fields.js
   :language: javascript
   :copyable: true
   :category: usage example

The pattern ``"$**"`` includes all fields in the document. Use the
``wildcardProjection`` field to limit the index to fields you specify.
For complete documentation on ``wildcardProjection``, see 
`createIndex-method-wildcard-option`.

If a field is a nested document or array, the wildcard index recurses
into it and indexes all scalar fields in the document or array.

The wildcard index supports queries on any scalar field included in
the ``wildcardProjection``:

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-wildcard-include-specific-fields/find.snippet.find-wildcard-include-specific-fields.js
   :language: javascript
   :copyable: true
   :category: usage example

> **Note:** 

   .. include:: /includes/extracts/wildcard-index-inclusion-exclusion.rst

.. _createIndex-method-wildcard-exclusion:

### Omit Specific Fields from Wildcard Index Coverage

This example uses a wildcard index and a ``wildcardProjection``
document to index the scalar fields for each document in the collection.

The wildcard index excludes the ``tomatoes.viewer`` and
``tomatoes.critic`` fields:

code-examples/tested/command-line/mongosh/indexes/wildcard/create-wildcard/create-wildcard-omit-specific-fields/create.snippet.create-wildcard-omit-specific-fields.js
   :language: javascript
   :copyable: true
   :category: usage example

The wildcard pattern ``"$**"`` includes all of the fields in the
document. However, the ``wildcardProjection`` field excludes the
specified fields from the index.

For complete documentation on ``wildcardProjection``, see 
`createIndex-method-wildcard-option`.

If a field is a nested document or array, the wildcard
index recurses into the document or array and indexes all scalar fields in 
the document or array.

The index can support queries on any scalar field **except** those
excluded by ``wildcardProjection``:

code-examples/tested/command-line/mongosh/indexes/wildcard/find-wildcard/find-wildcard-omit-specific-fields/find.snippet.find-wildcard-omit-specific-fields.js
   :copyable: false
   :language: javascript
   :category: usage example

> **Note:** 

   .. include:: /includes/extracts/wildcard-index-inclusion-exclusion.rst

### Create Index With Commit Quorum

The following operation creates an index with a :ref:`commit quorum
<createIndex-method-commitQuorum>` of ``"majority"``, or a 
simple majority of data-bearing voting members:

code-examples/tested/command-line/mongosh/indexes/commit-quorum/create.snippet.create-index-commit-quorum.js
   :copyable: true
   :language: javascript
   :category: usage example

The :term:`primary` marks index build as ready only after a simple
majority of data-bearing voting members "vote" to commit the index
build. For more information on index builds and the voting process, see
`index-operations-replicated-build`.

## Additional Information

- The `/indexes` section of this manual for full
  documentation of indexes and indexing in MongoDB.

- `db.collection.getIndexes()` to view the specifications of
  existing indexes for a collection.

- :ref:`<index-type-text>` for details on creating ``text``
  indexes.

- `index-feature-geospatial` for geospatial queries.

- `index-feature-ttl` for expiration of data.
