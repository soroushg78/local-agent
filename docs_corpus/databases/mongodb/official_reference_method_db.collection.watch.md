======================================

# db.collection.watch() (mongosh method)

## Definition

.. method:: db.collection.watch( pipeline, options )

   .. |dbcommand| replace:: `aggregate` command with the
      `$changeStream` aggregation stage

   *For replica sets and sharded clusters only*

   Opens a `change stream cursor` on the 
   collection.

   :returns:
      A `cursor` that remains open as long as a connection to the
      MongoDB deployment remains open *and* the collection exists.
      See `/reference/change-events` for examples of change
      event documents.

### Parameters

## Fields

The ``options`` document can contain the following fields and values:

.. seealso::

   `db.watch()` and `Mongo.watch()`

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

## Availability

### Deployment

`db.collection.watch()` is available for replica set and
sharded cluster deployments :

- For a replica set, you can issue `db.collection.watch()` on
  any data-bearing member.

- For a sharded cluster, you must issue `db.collection.watch()`
  on a `~bin.mongos` instance.

### Storage Engine

You can only use `db.collection.watch()` with the :ref:`Wired
Tiger storage engine <storage-wiredtiger>`.

### Read Concern ``majority`` Support

## Behavior

- `db.collection.watch()` only notifies on data changes that have
  persisted to a majority of data-bearing members.

- .. include:: /includes/extracts/changestream-cursor-open.rst

### Resumability

.. |watchmethod| replace:: `db.collection.watch()`

### Full Document Lookup of Update Operations

## Access Control

When running with access control, the user must have the
:authaction:`find` and :authaction:`changeStream` privilege actions on
the `collection resource`. That is, a user must
have a `role` that grants the following :ref:`privilege
<privileges>`:

```javascript
{ resource: { db: <dbname>, collection: <collection> }, actions: [ "find", "changeStream" ] }
```

The built-in :authrole:`read` role provides the appropriate
privileges.

## Cursor Iteration

MongoDB provides multiple ways to iterate on a cursor. 

The `cursor.hasNext()` method blocks and waits for the next
event. To monitor the ``watchCursor`` cursor and iterate over the
events, use ``hasNext()`` like this:

```javascript
while (!watchCursor.isClosed()) {
   if (watchCursor.hasNext()) {
     firstChange = watchCursor.next();
     break;
   }
}
```

The `cursor.tryNext()` method is non-blocking. To monitor
the ``watchCursor`` cursor and iterate over the events, use
``tryNext()`` like this:

```javascript
while (!watchCursor.isClosed()) {
  let next = watchCursor.tryNext()
  while (next !== null) {
    printjson(next);
    next = watchCursor.tryNext()
  }
}
```

## Examples

### Open a Change Stream

The following operation opens a change stream cursor against the 
``data.sensors`` collection:

```javascript
watchCursor = db.getSiblingDB("data").sensors.watch()
```

Iterate the cursor to check for new events. Use the
`cursor.isClosed()` method with the `cursor.tryNext()`
method to ensure the loop only exits if the change stream cursor is
closed *and* there are no objects remaining in the latest batch:

```javascript
while (!watchCursor.isClosed()) {
  let next = watchCursor.tryNext()
  while (next !== null) {
    printjson(next);
    next = watchCursor.tryNext()
  }
}
```

For complete documentation on change stream output, see
`change-stream-output`.

> **Note:** 

  You cannot use ``isExhausted()`` with :ref:`change streams
  <changeStreams>`.

### Change Stream with Full Document Update Lookup

> **Note:** 

   For situations involving rapid deletions or traffic spikes, configuring
   ``fullDocument: "updateLookup"`` with a `$match` filter can cause
   'Resume Token Not Found' errors. This occurs when a document deletion causes
   the ``fullDocument`` field to return a null value, because there is no
   matching document, which then prevents the change stream from finding 
   the resume token.
   
   Instead, use Pre- and Post-Images with ``fullDocumentBeforeChange:
   "whenAvailable"`` and ``fullDocument: "whenAvailable"``. See the :ref:`Change Streams with Document Pre- and Post-Images
   <db.collection.watch-change-streams-pre-and-post-images-example>` section.

Set the ``fullDocument`` option to ``"updateLookup"`` to direct the
change stream cursor to lookup the most current majority-committed
version of the document associated to an update change stream event.

The following operation opens a change stream cursor against
the ``data.sensors`` collection using the 
``fullDocument : "updateLookup"`` option.

```javascript
watchCursor = db.getSiblingDB("data").sensors.watch(
   [],
   { fullDocument : "updateLookup" }
)
```

Iterate the cursor to check for new events. Use the
`cursor.isClosed()` method with the `cursor.tryNext()`
method to ensure the loop only exits if the change stream cursor is
closed *and* there are no objects remaining in the latest batch:

```javascript
while (!watchCursor.isClosed()) {
  let next = watchCursor.tryNext()
  while (next !== null) {
    printjson(next);
    next = watchCursor.tryNext()
  }
}
```

For any update operation, the change event returns the result of the
document lookup in the ``fullDocument`` field.

For an example of the full document update output, see  :ref:`change
stream update event <change-streams-update-event>`.

For complete documentation on change stream output, see
`change-stream-output`.

.. _db.collection.watch-change-streams-pre-and-post-images-example:

### Change Streams with Document Pre- and Post-Images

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

### Create Collection

Create a ``temperatureSensor`` collection that has
:ref:`changeStreamPreAndPostImages
<db.createCollection.changeStreamPreAndPostImages>` enabled:

```javascript
db.createCollection(
   "temperatureSensor",
   { changeStreamPreAndPostImages: { enabled: true } }
)
```

Populate the ``temperatureSensor`` collection with temperature readings:

```javascript
db.temperatureSensor.insertMany( [
   { "_id" : 0, "reading" : 26.1 },
   { "_id" : 1, "reading" : 25.9 },
   { "_id" : 2, "reading" : 24.3 },
   { "_id" : 3, "reading" : 22.4 },
   { "_id" : 4, "reading" : 24.6 }
] )
```

The following sections show change stream examples for document pre- and
post-images that use the ``temperatureSensor`` collection.

### Change Stream with Document Pre-Image

You use the ``fullDocumentBeforeChange: "whenAvailable"`` setting to
output the document pre-image, if available. The pre-image is the
document before it was replaced, updated, or deleted. There is no
pre-image for an inserted document.

The following example creates a change stream cursor for the
``temperatureSensor`` collection using ``fullDocumentBeforeChange:
"whenAvailable"``:

```javascript
watchCursorFullDocumentBeforeChange = db.temperatureSensor.watch(
   [],
   { fullDocumentBeforeChange: "whenAvailable" }
)
```

The following example uses the cursor to check for new change stream
events:

```javascript
while ( !watchCursorFullDocumentBeforeChange.isClosed() ) {
   if ( watchCursorFullDocumentBeforeChange.hasNext() ) {
      printjson( watchCursorFullDocumentBeforeChange.next() );
   }
}
```

In the example:

- The ``while`` loop runs until the cursor is closed.

- `~cursor.hasNext()` returns ``true`` if the cursor has
  documents.

The following example updates the ``reading`` field for a
``temperatureSensor`` document:

```javascript
db.temperatureSensor.updateOne(
   { _id: 2 },
   { $set: { reading: 22.1 } }
)
```

After the ``temperatureSensor`` document is updated, the change event
outputs the document pre-image in the ``fullDocumentBeforeChange``
field. The pre-image contains the ``temperatureSensor`` document
``reading`` field before it was updated. For example:

```javascript
{
   "_id" : {
      "_data" : "82624B21...",
      "_typeBits" : BinData(0,"QA==")
   },
   "operationType" : "update",
   "clusterTime" : Timestamp(1649090957, 1),
   "ns" : {
      "db" : "test",
      "coll" : "temperatureSensor"
   },
   "documentKey" : {
      "_id" : 2
   },
   "updateDescription" : {
      "updatedFields" : {
         "reading" : 22.1
      },
      "removedFields" : [ ],
      "truncatedArrays" : [ ]
   },
   "fullDocumentBeforeChange" : {
      "_id" : 2,
      "reading" : 24.3
   }
}
```

.. seealso::

   - For document update output details, see :ref:`change
     stream update events <change-streams-update-event>`.

   - For change stream output details, see `change-stream-output`.

### Change Stream with Document Post-Image

You use the ``fullDocument: "whenAvailable"`` setting to output the
document post-image, if available. The post-image is the document after
it was inserted, replaced, or updated. There is no post-image for a
deleted document.

The following example creates a change stream cursor for the
``temperatureSensor`` collection using ``fullDocument:
"whenAvailable"``:

```javascript
watchCursorFullDocument = db.temperatureSensor.watch(
   [],
   { fullDocument: "whenAvailable" }
)
```

The following example uses the cursor to check for new change stream
events:

```javascript
while ( !watchCursorFullDocument.isClosed() ) {
   if ( watchCursorFullDocument.hasNext() ) {
      printjson( watchCursorFullDocument.next() );
   }
}
```

In the example:

- The ``while`` loop runs until the cursor is closed.

- `~cursor.hasNext()` returns ``true`` if the cursor has
  documents.

The following example updates the ``reading`` field for a
``temperatureSensor`` document:

```javascript
db.temperatureSensor.updateOne(
   { _id: 1 },
   { $set: { reading: 29.5 } }
)
```

After the ``temperatureSensor`` document is updated, the change event
outputs the document post-image in the ``fullDocument`` field. The
post-image contains the ``temperatureSensor`` document ``reading`` field
after it was updated. For example:

```javascript
{
   "_id" : {
      "_data" : "8262474D...",
      "_typeBits" : BinData(0,"QA==")
   },
   "operationType" : "update",
   "clusterTime" : Timestamp(1648840090, 1),
   "fullDocument" : {
      "_id" : 1,
      "reading" : 29.5
   },
   "ns" : {
      "db" : "test",
      "coll" : "temperatureSensor"
   },
   "documentKey" : {
      "_id" : 1
   },
   "updateDescription" : {
      "updatedFields" : {
         "reading" : 29.5
      },
      "removedFields" : [ ],
      "truncatedArrays" : [ ]
   }
}
```

.. seealso::

   - For document update output details, see :ref:`change
     stream update events <change-streams-update-event>`.

   - For change stream output details, see `change-stream-output`.

### Change Stream with Aggregation Pipeline Filter

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-change-stream-modification-error.rst

The following operation opens a change stream cursor against the 
``data.sensors`` collection using an aggregation pipeline to
filter only ``insert`` events:

```javascript
watchCursor = db.getSiblingDB("data").sensors.watch(
   [
      { $match : {"operationType" : "insert" } }
   ]
)
```

Iterate the cursor to check for new events. Use the
`cursor.isClosed()` method with the `cursor.hasNext()`
method to ensure the loop only exits if the change stream cursor is
closed *and* there are no objects remaining in the latest batch:

```javascript
while (!watchCursor.isClosed()){
   if (watchCursor.hasNext()){
      printjson(watchCursor.next());
   }
}
```

The change stream cursor only returns change events where the 
``operationType`` is ``insert``. For complete documentation on
change stream output, see `change-stream-output`. 

### Resuming a Change Stream

Every  document returned by a change stream cursor includes a resume
token as the ``_id`` field. To resume a change stream, pass the entire
``_id`` document of the change event you want to resume from to
either the ``resumeAfter`` or ``startAfter`` option of
`~db.collection.watch()`.

The following operation resumes a change stream cursor against the 
``data.sensors`` collection using a resume token. This
assumes that the operation that generated the resume token has not
rolled off the cluster's oplog. 

```javascript
let watchCursor = db.getSiblingDB("data").sensors.watch();
let firstChange;

while (!watchCursor.isClosed()) {
   if (watchCursor.hasNext()) {
     firstChange = watchCursor.next();
     break;
   }
}

watchCursor.close();

let resumeToken = firstChange._id;

resumedWatchCursor = db.getSiblingDB("data").sensors.watch(
[],
   { resumeAfter : resumeToken }
)
```

Iterate the cursor to check for new events. Use the
`cursor.isClosed()` method with the `cursor.hasNext()`
method to ensure the loop only exits if the change stream cursor is
closed *and* there are no objects remaining in the latest batch:

```javascript
while (!resumedWatchCursor.isClosed()){
   if (resumedWatchCursor.hasNext()){
      print(resumedWatchCursor.next());
   }
}
```

See `change-stream-resume` for complete documentation on
resuming a change stream.
