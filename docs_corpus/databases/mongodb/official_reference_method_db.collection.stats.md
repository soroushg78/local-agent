======================================

# db.collection.stats() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/aggregation/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/aggregation/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/aggregation/
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_aggregate.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/aggregation/
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/aggregation/aggregation-tutorials/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/aggregation/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/aggregation/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/aggregation/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/aggregation/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/aggregation/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/aggregation/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/aggregation/
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/aggregation/
      :id: rust

## Definition

.. method:: db.collection.stats(<option>)

   .. |dbcommand| replace:: `collStats` command

   Returns statistics about the collection.

   :returns: A :term:`document` that contains statistics on the specified
      collection. See `collStats` for a breakdown of the returned
      statistics.

> **Note:** 

   `db.collection.stats()` internally calls the 
   `$collStats` aggregation stage by default. 

## Syntax

The method has the following format:
   

```javascript
db.collection.stats({
   scale: <num>,                   // Optional
   indexDetails: <boolean>,        // Optional
   indexDetailsKey: <document>,    // Optional
   indexDetailsName: <string>.     // Optional
})
```

## Fields

   * - ``indexDetails``
   
     - boolean
   
     - Optional. If ``true``, `db.collection.stats()` returns 
       :data:`index details <collStats.indexDetails>`
       in addition to the collection stats. 
       
       Only works for `WiredTiger` storage engine.
       
       Defaults to ``false``.

   * - ``indexDetailsKey``
   
     - document
   
     - Optional. If ``indexDetails`` is ``true``, you can use ``indexDetailsKey`` to filter 
       index details by specifying the index key specification. 
       Only the index that exactly matches ``indexDetailsKey`` will be returned.
       
       If no match is found, :data:`~collStats.indexDetails` will display 
       statistics for all indexes.
       
       Use `~db.collection.getIndexes()` to discover index keys. You cannot 
       use ``indexDetailsKey`` with ``indexDetailsName``.

   
   * - ``indexDetailsName``
   
     - string
   
     - Optional. If ``indexDetails`` is ``true``, you can use ``indexDetailsName`` to 
       filter index details by specifying the index ``name``. 
       Only the index name that exactly 
       matches ``indexDetailsName`` will be returned.
       
       If no match is found, :data:`~collStats.indexDetails` will display 
       statistics for all indexes.
       
       Use `~db.collection.getIndexes()` to discover index names. You cannot 
       use ``indexDetailsName`` with ``indexDetailsField``.

To specify just the ``scale`` factor, MongoDB supports the legacy
format:
   

```javascript
db.collection.stats(<number>)
```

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

## Behavior

### Scaled Sizes

Unless otherwise specified by the metric name (such as ``"bytes
currently in the cache"``), values related to size are displayed in
bytes and can be overridden by ``scale``.

The scale factor rounds the affected size values to whole numbers.

### Storage Engine

Depending on the storage engine, the data returned may differ. For details on
the fields, see `output details`.

### Accuracy after Unexpected Shutdown

.. |cmd| replace:: `db.collection.stats()`
.. |opt| replace:: count and size

After an unclean shutdown of a `~bin.mongod` using the :doc:`Wired Tiger
</core/wiredtiger>` storage engine, |opt| statistics reported by
|cmd| may be inaccurate.

The amount of drift depends on the number of insert, update, or delete
operations performed between the last :ref:`checkpoint
<storage-wiredtiger-checkpoints>` and the unclean shutdown. Checkpoints
usually occur every 60 seconds. However, `~bin.mongod` instances running
with non-default :option:`--syncdelay <mongod --syncdelay>` settings may have more or less frequent
checkpoints.

Run `validate` on each collection on the `~bin.mongod`
to restore statistics after an unclean shutdown.

After an unclean shutdown:

- `validate` updates the :ref:`count statistic
  <collstat-count>` in the `collStats` :ref:`output
  <collStats-output>` with the latest value.

- Other statistics like the number of documents inserted or removed in
  the `collStats` `output` are
  estimates.

### Replica Set Member State Restriction

.. |operations| replace:: `collStats`

### Index Filter Behavior

Filtering on ``indexDetails`` using either ``indexDetailsKey`` or
``indexDetailsName`` will only return a single matching index.
If no exact match is found, ``indexDetails`` will show information
on all indexes for the collection.

The ``indexDetailsKey`` field takes a document of the following form:

```javascript
{ '<string>' : <value>, '<string>' : <value>, ... }
```

Where ``<string>>`` is the field that is indexed and ``<value>`` is either
the direction of the index, or the special index type such as ``text`` or
``2dsphere``. See `index types` for the full list of
index types.

Starting in MongoDB 8.0, use query settings instead of adding
`index filters`. Index filters are deprecated
starting in MongoDB 8.0.

Query settings have more functionality than index filters. Also, index
filters aren't persistent and you cannot easily create index filters for
all cluster nodes. To add query settings and explore examples, see
`setQuerySettings`.

### Unexpected Shutdown and Count

For MongoDB instances using the `WiredTiger`
storage engine, after an unclean shutdown, statistics on size and count
may off by up to 1000 documents as reported by `collStats`,
`dbStats`, `count`. To restore the correct
statistics for the collection, run `validate` on the
collection.

### In-Progress Indexes

The `db.collection.stats` includes information on indexes currently 
being built. For details, see:

- :data:`collStats.nindexes`
- :data:`collStats.indexDetails`
- :data:`collStats.indexBuilds`
- :data:`collStats.totalIndexSize`
- :data:`collStats.indexSizes`

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Basic Stats Lookup

The following operation returns stats on the ``movies`` collection in
the ``sample_mflix`` database:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-basic.snippet.stats-basic.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-basic-output.sh
   :language: javascript
```

If you do not specify a ``scale`` parameter, all size values are in
``bytes``.

### Stats Lookup With Scale

The following operation returns the size values in ``kilobytes``
instead of ``bytes`` by specifying a ``scale`` of ``1024``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-scale.snippet.stats-scale.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-scale-output.sh
   :language: javascript
```

### Statistics Lookup With Index Details

The following operation returns an ``indexDetails`` field that
contains information related to each of the indexes within the
collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-index-details.snippet.stats-index-details.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-index-details-output.sh
   :language: javascript
```

### Statistics Lookup With Filtered Index Details

To filter the indexes in the :data:`~collStats.indexDetails` field,
specify the index keys with the ``indexDetailsKey`` option or the
index name with the ``indexDetailsName`` option. To discover the index
keys and names, use `db.collection.getIndexes()`.

Given the following index:

```javascript
{
   "ns" : "sample_mflix.movies",
   "v" : 2,
   "key" : {
      "_fts" : "text",
      "_ftsx" : 1
   },
   "name" : "cast_text_fullplot_text_genres_text_title_text",
   "weights" : {
      "cast" : 1,
      "fullplot" : 1,
      "genres" : 1,
      "title" : 1
   },
   "default_language" : "english",
   "language_override" : "language",
   "textIndexVersion" : 3
}
```

The following operation filters the ``indexDetails`` document to a
single index using the ``indexDetailsKey`` option.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-index-details-key.snippet.stats-index-details-key.js
   :language: javascript
   :category: usage example

The following operation filters the ``indexDetails`` document to a
single index using the ``indexDetailsName`` option.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-index-details-name.snippet.stats-index-details-name.js
   :language: javascript
   :category: usage example

Both operations return the same output:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.stats/stats-index-details-key-output.sh
   :language: javascript
   :copyable: false

For an explanation of the output, see
`output details`.

.. seealso::

   `$collStats`
