======================================

# db.createCollection() (mongosh method)

## Definition

.. method:: db.createCollection(name, options)

   Creates a new collection. For `views`,
   see `db.createView()`.

   MongoDB creates a collection implicitly when you first reference it
   in a command. Use ``db.createCollection()`` primarily to create
   collections that use specific options, including:
   
   - :term:`Capped collection <capped collection>`.
   - :term:`Clustered collection <clustered collection>`.
   - New collection that uses :ref:`schema validation
     <schema-validation-overview>`.

   ``db.createCollection()`` is a wrapper around the database
   command `create`.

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

.. _db-create-collection-syntax:

## Syntax

The ``db.createCollection()`` method has the following 
prototype form:

```javascript
db.createCollection( <name>,
    {
      capped: <boolean>,
      timeseries: {                  // Added in MongoDB 5.0
         timeField: <string>,        // required for time series collections
         metaField: <string>,
         granularity: <string>,
         bucketMaxSpanSeconds: <number>,  // Added in MongoDB 6.3
         bucketRoundingSeconds: <number>  // Added in MongoDB 6.3
      },
      expireAfterSeconds: <number>,
      clusteredIndex: <document>,  // Added in MongoDB 5.3
      changeStreamPreAndPostImages: <document>,  // Added in MongoDB 6.0
      size: <number>,
      max: <number>,
      storageEngine: <document>,
      validator: <document>,
      validationLevel: <string>,
      validationAction: <string>,
      indexOptionDefaults: <document>,
      viewOn: <string>,
      pipeline: <pipeline>,
      collation: <document>,
      writeConcern: <document>,
      encryptedFields: <document>
    }
  )
```

.. _create_collection_parameters:

The ``db.createCollection()`` method has the following parameters:

The ``options`` document contains the following fields:

   * - ``timeseries.bucketMaxSpanSeconds``
 
     - integer
 
     - Optional, used with ``bucketRoundingSeconds`` as an
       alternative to ``granularity``. Sets the maximum time between
       timestamps in the same bucket. Possible values are 1-31536000.
       If you set ``bucketMaxSpanSeconds``, you must set
       ``bucketRoundingSeconds`` to the same value.

       To downgrade below MongoDB 6.3, you must either modify the
       collection to use the corresponding ``granularity`` value, or
       drop the collection. For details, see `collMod`.

   * - ``timeseries.bucketRoundingSeconds``
 
     - integer
 
     - Optional, used with ``bucketMaxSpanSeconds`` as an alternative
       to ``granularity``. Sets the number of seconds to round down
       by when MongoDB sets the minimum timestamp for a new bucket.
       Must be equal to ``bucketMaxSpanSeconds``.

       For example, setting both parameters to ``1800`` rounds new
       buckets down to the nearest 30 minutes. If a document with a
       time of ``2023-03-27T18:24:35Z`` does not fit an
       existing bucket, MongoDB creates a new bucket with a minimum
       time of ``2023-03-27T18:00:00Z`` and a maximum time of
       ``2023-03-27T18:30:00Z``.

   * - ``expireAfterSeconds``

     - number
     - .. _db.createCollection.expireAfterSeconds:
        
       Optional. Specifies the seconds after which documents in a
       :term:`time series collection` or :term:`clustered collection`
       expire. MongoDB deletes expired documents automatically.

       For clustered collections, the documents are deleted
       automatically based on the clustered index key ``_id`` and
       the values must be date types. See `index-feature-ttl`.

   * - ``clusteredIndex``
     - document
     - .. _db.createCollection.clusteredIndex:
        
       .. include:: /includes/clustered-index-fields.rst

   * - ``changeStreamPreAndPostImages``
     - document
     - .. _db.createCollection.changeStreamPreAndPostImages:
        
       .. include:: /includes/change-stream-pre-and-post-images-field.rst

       For a ``db.createCollection()`` example on this page,
       see
       `createCollection-change-stream-pre-and-post-images-example`.

       .. versionadded:: 6.0

   * - ``size``
     - number
     - Optional. Specify a maximum size in bytes for a capped
       collection. Once a capped collection reaches its maximum size,
       MongoDB removes the older documents to make space for the new
       documents. The ``size`` field is required for capped collections
       and ignored for other collections.
          
   * - ``max``
     - number
     - Optional. The maximum number of documents allowed in the capped
       collection. The ``size`` limit takes precedence over this limit.
       If a capped collection reaches the ``size`` limit before it
       reaches the maximum number of documents, MongoDB removes old
       documents. If you prefer to use the ``max`` limit, ensure that
       the ``size`` limit, which is required for a capped collection,
       is sufficient to contain the maximum number of documents.
            
   * - ``storageEngine``
     - document
     - Optional. Available for the WiredTiger storage engine only.

       Specifies storage engine configuration on a per-collection
       basis. The value of the ``storageEngine`` option takes the
       following form:

       .. code-block:: javascript

          { <storage-engine-name>: <options> }

       Storage engine configuration specified when creating collections
       are validated and logged to the :term:`oplog` during replication
       to support replica sets with members that use different storage
       engines.

       .. include:: /includes/fact-encryption-options-create-collection.rst

       For details, see `create-collection-storage-engine-options`.

   * - ``validator``
     - document
   
     - Optional. Specifies :ref:`validation rules or expressions
       <schema-validation-overview>` for the collection.
          
       The ``validator`` option takes a document that specifies the
       validation rules or expressions. You can specify the expressions
       using the same operators as the :ref:`query operators
       <query-selectors>` except for `$near`,
       `$nearSphere`, `$text`, and `$where`.

       To learn how to create a collection with schema validation,
       see `schema-validation-json`.
   
   * - ``validationLevel``
     - string
     - Optional. Determines how strictly MongoDB applies the
       validation rules to existing documents during an update.
          
       .. include:: /includes/extracts/table-validationLevel-values.rst

       To see an example that uses ``validationLevel``, see
       `schema-specify-validation-level`.

   * - ``validationAction``
     - string
     - Optional. Determines whether to ``error`` on invalid documents
       or just ``warn`` about the violations but allow invalid
       documents to be inserted.
          
       :gold:`IMPORTANT:` Validation of documents only applies to those
       documents as determined by the ``validationLevel``.
          
       To see an example that uses ``validationAction``, see
       `schema-validation-handle-invalid-docs`.
   
   * - ``indexOptionDefaults``
     - document
     - Optional. Specifies a default configuration for indexes in the
       collection.
          
       The ``indexOptionDefaults`` option accepts a ``storageEngine``
       document, which should take the following form:
          
       .. code-block:: javascript
          
          { <storage-engine-name>: <options> }
          
       Storage engine configuration specified when creating indexes are
       validated and logged to the :term:`oplog` during replication to
       support replica sets with members that use different storage
       engines.
          
   * - ``viewOn``
     - string
   
     - The name of the source collection or view from which to create
       a view. For details, see `db.createView()`.
          
   * - ``pipeline``
     - array
     - An array that consists of the :ref:`aggregation pipeline stage(s)
       <aggregation-pipeline>`.  `db.createView` creates a
       view by applying the specified ``pipeline`` to the ``viewOn``
       collection or view. For details, see `db.createView()`.    
   
   * - ``collation``
     - document
     - Specifies the default `collation` for the
       collection.
          
       .. include:: /includes/extracts/collation-description.rst
          
       .. include:: /includes/extracts/collation-option-specification.rst
          
       .. include:: /includes/extracts/collation-collection-level.rst
          
       .. include:: /includes/extracts/collation-unspecified.rst
          
       For a collection, you can only specify the collation during the
       collection creation. Once set, you cannot modify the collection's
       default collation.
          
       For an example, see `createCollection-collation-example`.
          
   * - ``writeConcern``
     - document
   
     - Optional. A document that expresses the :ref:`write concern
       <write-concern>` for the operation. Omit to use the default write
       concern.
          
       .. include:: /includes/extracts/mongos-operations-wc-create.rst

   * - ``encryptedFields``    
     - document
     - Optional. A document that configures :ref:`{+qe+}
       <qe-manual-feature-qe>` for the collection being created.

       .. include:: /includes/fact-encryptedFieldsConfig-intro.rst

       For a helper that creates an encrypted collection, see
       `db.createEncryptedCollection()`.
       
       For details, see `qe-tutorials`.

## Access Control

## Behavior

### Resource Locking

### Transactions

.. |operation| replace:: ``db.createCollection()``

### Collection or View with Same Name and Options

If you run |operation| with the same name and options as an existing 
collection or view, |operation| returns success.

## Examples

### Create a Capped Collection

Capped collections have a maximum size and, optionally, a maximum
document count. When a capped collection reaches its maximum size,
MongoDB removes older documents to make room for new ones. The
following example creates a capped collection named ``log``:

```javascript
db.createCollection("log", { capped : true, size : 5242880, max : 5000 } )
```

This command creates a collection named ``log`` with a maximum size of 5
megabytes and a maximum of 5000 documents.

See `manual-capped-collection` for more
information about capped collections.

### Create a Time Series Collection

To create a :term:`time series collection` that captures weather data
for the past 24 hours, issue this command:

```javascript
db.createCollection(
    "weather24h",
    {
       timeseries: {
          timeField: "timestamp",
          metaField: "data",
          granularity: "hours"
       },
       expireAfterSeconds: 86400
    }
)
```

Alternately, to create the same collection but limit each bucket to
timestamp values within the same hour, issue this command:

```javascript
db.createCollection(
    "weather24h",
    {
       timeseries: {
          timeField: "timestamp",
          metaField: "data",
          bucketMaxSpanSeconds: 3600,
          bucketRoundingSeconds: 3600
       },
       expireAfterSeconds: 86400
    }
)
```

### Create a Clustered Collection

The following `db.createCollection()` example adds a
`clustered collection` named ``stocks``:

code-examples/tested/command-line/mongosh/collections/clustered/create/create-by-method.snippet.create-by-method.js
   :language: javascript
   :copyable: true
   :category: usage example

In the example, :ref:`clusteredIndex
<db.createCollection.clusteredIndex>` specifies:

.. |clustered-index-name| replace:: ``"name": "stocks clustered key"``

- ``"key": { _id: 1 }``, which sets the clustered index key to the
  ``_id`` field.

- ``"unique": true``, which indicates the clustered index key value must
  be unique.

- |clustered-index-name|, which sets the clustered index name.

.. _createCollection-change-stream-pre-and-post-images-example:

### Create a Collection with Change Stream Pre- and Post-Images for Documents

Starting in MongoDB 6.0, you can use :ref:`change stream events
<change-stream-output>` to output the version of a document before and
after changes (the document pre- and post-images):

- The pre-image is the document before it was replaced, updated, or
  deleted. There is no pre-image for an inserted document.

- The post-image is the document after it was inserted, replaced, or
  updated. There is no post-image for a deleted document.

- Enable ``changeStreamPreAndPostImages`` for a collection using
  `db.createCollection()`, `create`, or
  `collMod`. For example, when using the ``collMod`` command: 

  .. code-block:: javascript
     :copyable: true
     
     db.runCommand( { 
        collMod: <collection>,
        changeStreamPreAndPostImages: { enabled: true }
     } )

To check the current ``changeStreamPreAndPostImages`` setting for a
collection, run `db.getCollectionInfos()`:

```javascript
.. input::
   :language: javascript

   db.getCollectionInfos( {
     name: "<collection>"
   } )[0].options.changeStreamPreAndPostImages

.. output::
   :language: javascript

   { changeStreamPreAndPostImages: { enabled: true } }
```

The following example creates a collection that has
:ref:`changeStreamPreAndPostImages
<db.createCollection.changeStreamPreAndPostImages>` enabled:

```javascript
db.createCollection(
   "temperatureSensor",
   { changeStreamPreAndPostImages: { enabled: true } }
);
```

Pre- and post-images are not available for a :ref:`change stream event
<change-stream-output>` if the images were:

- Not enabled on the collection at the time of a document update or
  delete operation.

- Removed after the pre- and post-image retention time set in
  ``expireAfterSeconds``.
  
  - The following example sets ``expireAfterSeconds`` to ``100``
    seconds on an entire cluster:

    .. code-block:: javascript

       use admin
       db.runCommand( {
          setClusterParameter:
             { changeStreamOptions: {
                preAndPostImages: { expireAfterSeconds: 100 }
             } }
       } )

    .. note:: 

       The `setClusterParameter` command is not supported in MongoDB 
       Atlas clusters. For information on Atlas support for all commands, see 
       `unsupported-commands`.

  - The following example returns the current ``changeStreamOptions``
    settings, including ``expireAfterSeconds``:

    .. code-block:: javascript

       db.adminCommand( { getClusterParameter: "changeStreamOptions" } )

  - Setting ``expireAfterSeconds`` to ``off`` uses the default retention
    policy: pre- and post-images are retained until the corresponding
    change stream events are removed from the :term:`oplog`.

  - If a change stream event is removed from the oplog, then the
    corresponding pre- and post-images are also deleted regardless of
    the ``expireAfterSeconds`` pre- and post-image retention time.

Additional considerations:

- Enabling pre- and post-images consumes storage space and adds
  processing time. Only enable pre- and post-images if you need them.

- Limit the change stream event size to less than 16 mebibytes. To limit
  the event size, you can:

  - Limit the document size to 8 megabytes. You can request pre- and
    post-images simultaneously in the :ref:`change stream output
    <change-stream-output>` if other change stream event fields like
    ``updateDescription`` are not large.

  - Request only post-images in the change stream output for documents
    up to 16 mebibytes if other change stream event fields like
    ``updateDescription`` are not large.

  - Request only pre-images in the change stream output for documents up
    to 16 mebibytes if:
    
    - document updates affect only a small fraction of the document
      structure or content, *and*
    
    - do not cause a ``replace`` change event. A ``replace`` event
      always includes the post-image.

- To request a pre-image, you set ``fullDocumentBeforeChange`` to
  ``required`` or ``whenAvailable`` in `db.collection.watch()`.
  To request a post-image, you set ``fullDocument`` using the same
  method.

- Pre-images are written to the :data:`config.system.preimages` 
  collection.
    
  - The ``config.system.preimages`` collection may become large. To
    limit the collection size, you can set ``expireAfterSeconds``
    time for the pre-images as shown earlier.

  - To monitor the size of ``config.system.preimages``, connect to a
    shard node on a sharded cluster or a `~bin.mongod` node
    on a replica set. Then, run the following commands:

    .. code-block:: javascript

       use config
       db.system.preimages.totalSize()
       db.system.preimages.stats()

    .. note::

       You must have the :authaction:`collStats` privilege action on the
       ``config.system.preimages`` collection to run these commands.

       To run these commands on an {+atlas+} deployment, you must have
       the :atlasrole:`atlasAdmin` role.

  - Pre-images are removed asynchronously by a background process.

> **Note:** Backward-Incompatible Feature

   .. include:: /includes/downgrade-for-pre-and-post-images.rst

.. seealso::

   - For change stream events and output, see
     `change-stream-output`.

   - To watch a collection for changes, see
     `db.collection.watch`.

   - For complete examples with the change stream output, see
     `db.collection.watch-change-streams-pre-and-post-images-example`.

.. _createCollection-collation-example:

### Specify Collation

You can specify `collation` at the collection or
`view` level. For example, the following
operation creates a collection, specifying a collation for the
collection (See `collation-document-fields` for descriptions of
the collation fields):

```javascript
db.createCollection( "myColl", { collation: { locale: "fr" } } );
```

This collation is used by indexes and operations that support
collation unless they explicitly specify a different collation. For
example, insert the following documents into ``myColl``:

```javascript
{ _id: 1, category: "café" }
{ _id: 2, category: "cafe" }
{ _id: 3, category: "cafE" }
```

The following operation uses the collection's collation:

```javascript
db.myColl.find().sort( { category: 1 } )
```

The operation returns documents in the following order:

```javascript
{ "_id" : 2, "category" : "cafe" }
{ "_id" : 3, "category" : "cafE" }
{ "_id" : 1, "category" : "café" }
```

The same operation on a collection that uses binary collation
(that is, no specific collation set) returns documents in the following order:

```javascript
{ "_id" : 3, "category" : "cafE" }
{ "_id" : 2, "category" : "cafe" }
{ "_id" : 1, "category" : "café" }
```

.. seealso::

   `create-view-w-collation`

.. _create-collection-storage-engine-options:

### Specify Storage Engine Options

You can specify collection-specific storage engine configuration
options when you create a collection with
``db.createCollection()``.

```javascript
db.createCollection(
   "users",
   { storageEngine: { wiredTiger: { configString: "<option>=<setting>" } } }
)
```

This operation creates a new collection named ``users`` with a
specific configuration string that MongoDB passes to the
``wiredTiger`` storage engine. 

For example, to specify the ``zlib`` compressor for file blocks in the
``users`` collection, set the ``block_compressor`` option with the
following command:

```javascript
db.createCollection(
   "users",
   { storageEngine: { wiredTiger: { configString: "block_compressor=zlib" } } }
)
```

Starting in MongoDB 7.2, you can't specify ``wiredTiger`` storage
engine encryption options when you create a collection with 
`db.createCollection()`. To configure encryption for 
the WiredTiger storage engine, see `security-encryption-at-rest`.
