===============================================

# db.collection.countDocuments() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/count/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/read-operations/count/
      :id: csharp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/read/count/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/crud/query/count/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/read-operations/count/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-countDocuments/
      :id: php
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/tutorial/#counting-documents
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/read/count/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/count/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://motor.readthedocs.io/en/stable/api-tornado/motor_collection.html#motor.motor_tornado.MotorCollection.count_documents
      :id: motor

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/read/count/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/usage-examples/count/
      :id: rust
   
   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/read/count-documents/
      :id: java-rs

   .. wayfinding-option:: https://mongocxx.org/api/current/classmongocxx_1_1v__noabi_1_1collection.html#a03c8eb29bfc93cecaefc0ef9773fced7
      :id: cpp

## Definition

.. method:: db.collection.countDocuments(query, options)

   Returns an integer for the number of documents that match the query 
   of the collection or view.  This method is available for use in 
   `transactions`.

## Compatibility

.. |operator-method| replace:: ``db.collection.countDocuments()``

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

The ``countDocuments()`` method has the following form:

```javascript
db.collection.countDocuments( <query>, <options> )
```

### Parameters

The ``countDocuments()`` method takes the following
parameters:

The ``options`` document can contain the following:

## Behavior

### Mechanics

Unlike `db.collection.count()`,
``countDocuments()`` does not use the metadata to
return the count. Instead, it performs an aggregation of the document
to return an accurate count, even after an unclean shutdown or in the
presence of :term:`orphaned documents <orphaned document>` in a sharded
cluster.

``countDocuments()`` wraps the following
aggregation operation and returns just the value of ``n``:

```javascript
db.collection.aggregate([
   { $match: <query> },
   { $group: { _id: null, n: { $sum: 1 } } }
])
```

### Empty or Non-Existing Collections and Views

``countDocuments()`` returns ``0`` on an empty or
non-existing collection or view.

.. _countDocuments-restrictions:

### Query Restrictions

You cannot use the following query operators as part of the query
expression for ``countDocuments()``:

### Transactions

When you use |countMethod| in a transaction, the resulting count will 
not filter out any uncommitted `multi-document transactions`.

.. |countMethod| replace:: ``countDocuments()``

.. |operation| replace:: ``countDocuments()``

### Client Disconnection

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Count all Documents in a Collection

To count the number of documents in the ``movies`` collection, use the
following operation:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.countDocuments/count-all/count-all.snippet.count-all-docs.js
   :language: javascript
   :category: usage example

> **Note:** 

   If you use ``db.collection.countDocuments()`` with an empty query
   filter, MongoDB performs a full collection scan which can be
   inefficient. To improve performance, this example specifies a
   `~cursor.hint()` to use the automatically generated ``_id``
   index. Alternatively, you can use a query filter that finds all
   documents such as ``{ "_id": { $gte: MinKey } }`` to count all
   documents using an index. 

### Count all Documents that Match a Query

This example counts the number of documents in the ``movies``
collection where the ``directors`` field contains ``"David Lynch"``:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.countDocuments/count-match/count-match.snippet.count-matched-docs.js
   :language: javascript
   :category: usage example

## Learn More

- `db.collection.estimatedDocumentCount()`
- `$group` and :group:`$sum`
- `count`
- `collStats pipeline stage with the count option`
