===========================================

# db.collection.getIndexes() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/indexes/#remove-an-index-using-a-name-field
      :id: java-sync

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-reactivestreams/com/mongodb/reactivestreams/client/MongoCollection.html#listIndexes()
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/indexes/#list-indexes
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/manage-collection-indexes/
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/mongocxx-3.10.2/classmongocxx_1_1v__noabi_1_1collection.html#a73fb27bd4181be98989813247a6255b0
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/4.8.0/api/pymongo/collection.html#pymongo.collection.Collection.list_indexes
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/indexes/#list-indexes
      :id: nodejs

   .. wayfinding-option:: https://pkg.go.dev/go.mongodb.org/mongo-driver/v2/mongo#IndexView.List
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/indexes/#list-indexes
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/indexes/#get-a-list-of-indexes-on-a-collection
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/indexes/#remove-an-index-using-a-name-field
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-collection/list-indexes.html?query=fun%20listIndexes():%20ListIndexesIterable%3CDocument%3E
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Indexable/ClassMethods.html#index_specification-instance_method
      :id: mongoid

   .. wayfinding-option:: https://docs.rs/mongodb/3.1.0/mongodb/struct.Collection.html#method.list_indexes
      :id: rust

## Definition

.. method:: db.collection.getIndexes()

   .. |dbcommand| replace:: `listIndexes` command

   Returns an array that holds a list of documents that identify and
   describe the existing indexes on the collection, including
   `hidden indexes` and indexes that are currently being built. 

   You must call
   `db.collection.getIndexes()` on a collection. For example:

   .. code-block:: javascript

      db.collection.getIndexes()

   Change ``collection`` to the name of the collection for which to
   return index information.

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

### {+fts+} Indexes

``getIndexes()`` does not return information on :atlas:`{+fts+} indexes
</atlas-search/atlas-search-overview/#fts-indexes>`. For information on Atlas 
Search indexes, use `$listSearchIndexes`.

.. |operation| replace:: `db.collection.getIndexes()`
.. |operations| replace:: `listIndexes`

### Client Disconnection

### Replica Set Member State Restriction

### Wildcard Indexes

Starting in MongoDB 6.3, 6.0.5, and 5.0.16, the ``wildcardProjection``
field stores the index projection in its submitted form. Earlier
versions of the server may have stored the projection in a normalized
form.

The server uses the index the same way, but you may notice a difference
in the output of the `listIndexes` and
`db.collection.getIndexes()` commands.

## Required Access

To run `db.collection.getIndexes()` when access control is
enforced, users must have privileges to :authaction:`listIndexes` on the
collection. 

The built-in role :authrole:`read` provides the required privileges to
run `db.collection.getIndexes()` for the collections in a
database.

## Output

`db.collection.getIndexes()` returns an array of documents that
hold index information for the collection. For example:

```javascript
[
   {
      "v" : 2,
      "key" : {
         "_id" : 1
      },
      "name" : "_id_"
   },
   {
      "v" : 2,
      "key" : {
         "status" : 1
      },
      "name" : "status_1"
   },
   {
      "v" : 2,
      "key" : {
         "points" : 1
      },
      "name" : "points_1"
   }
]
```

Index information includes the keys and options used to create the
index. The index option ``hidden`` is only available if the value is ``true``.

For information on the keys and index options, see
`db.collection.createIndex()`.
