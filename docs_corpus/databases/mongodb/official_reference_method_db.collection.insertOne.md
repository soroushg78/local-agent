==========================================

# db.collection.insertOne() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/write-operations/insert/#insert-a-single-document
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/insert-documents/#insert-one-document
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/write-operations/insert/#insert-one-document
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_insert_one.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/write/insert/#insert-one-document
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/insert/#insert-one-document
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/write-operations/insert/#insert-a-single-document
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/insert/#insert-a-document-1
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/write/insert/#insert-one-document
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/write-ops/#insert-a-document
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/insert/#insert-a-single-document
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/insert/#insert-one-document
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/crud/#standard
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/insert/#insert-a-document
      :id: rust

## Definition

.. method:: db.collection.insertOne()

   .. |dbcommand| replace:: `insert` command

   Inserts a single document into a collection.

   :returns:

      A document containing:

      - A boolean ``acknowledged`` as ``true`` if the operation ran with
        :term:`write concern` or ``false`` if write concern was disabled.
      - A field ``insertedId`` with the ``_id`` value of the
        inserted document.

## Compatibility

.. |operator-method| replace:: ``insertOne()``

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

## Syntax

``db.collection.insertOne()`` has the following
form:

```javascript
db.collection.insertOne(
    <document>,
    {
      writeConcern: <document>
    }
)
```

### Parameters

``insertOne()`` takes the following
parameters:

## Behaviors

### Collection and ``_id`` Field Creation

.. |method| replace:: ``insertOne()``

If the collection does not exist, then |method| creates the collection.

If the document to insert does not specify an :term:`_id` field, then `~bin.mongod`
adds the ``_id`` field and assigns a unique
`ObjectId` for the document. Most
drivers create an ObjectId and insert the ``_id`` field, but the
`~bin.mongod` will create and populate the ``_id`` if the driver or
application does not.

If the document contains an ``_id`` field, the ``_id`` value must be
unique within the collection to avoid duplicate key error.

### Explainability

``insertOne()`` is not compatible with
`db.collection.explain()`.

### Error Handling

On error, ``insertOne()`` throws either a ``writeError``
or ``writeConcernError`` exception.

### Schema Validation Errors

If your collection uses :ref:`schema validation
<schema-validation-overview>` and has ``validationAction`` set to 
``error``, inserting an invalid document throws a 
``MongoServerError`` and ``insertOne()`` fails.

### Transactions

### Collection Creation in Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``insertOne()``

### Oplog Entries

If an ``insertOne()`` operation successfully inserts a
document, the operation adds an entry on the :term:`oplog` (operations
log). If the operation fails, the operation does not add an entry on the
oplog. 

.. _insertOne-examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Insert a Document without Specifying an ``_id`` Field

The following example inserts a document without an ``_id`` field
into the ``movies`` collection:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertOne/insert-one-without-id.snippet.insert-one-without-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertOne/insert-one-without-id-output.sh
   :language: javascript
```

Because the document does not include ``_id``,
`~bin.mongod` creates and adds the ``_id`` field and
assigns it a unique `ObjectId` value.

The ``ObjectId`` values are specific to the machine and time when the
operation is run. As such, your values may differ from those in the
example.

### Insert a Document Specifying an ``_id`` Field

When you specify ``_id`` when inserting a document, the ``_id`` value 
must be unique within the collection. The following example inserts
a document into the ``movies`` collection and specifies ``_id``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertOne/insert-one-with-id.snippet.insert-one-with-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insertOne/insert-one-with-id-output.sh
   :language: javascript
```

Inserting a duplicate value for any key that is part of a :term:`unique
index`, such as ``_id``, throws an exception. The following attempts to insert
a document with a ``_id`` value that already exists:

```javascript
try {
   db.movies.insertOne( { _id: 10, title: "Inception", year: 2010 } );
} catch (e) {
   print (e);
}
```

Since ``_id: 10`` already exists, the following exception is thrown:

```javascript
WriteError({
   "index" : 0,
   "code" : 11000,
   "errmsg" : "E11000 duplicate key error collection: sample_mflix.movies index: _id_ dup key: { : 10.0 }",
   "op" : {
      "_id" : 10,
      "title" : "Inception",
      "year" : 2010
   }
})
```

.. _insertOne-override-write-concern:

### Increase Write Concern

Given a three member replica set, the following operation specifies a
``w`` of ``majority``, ``wtimeout`` of ``100``:

```javascript
try {
   db.movies.insertOne(
       { title: "Arrival", year: 2016 },
       { writeConcern: { w : "majority", wtimeout : 100 } }
   );
} catch (e) {
   print (e);
}
```

If the acknowledgment takes longer than the ``wtimeout`` limit, the following
exception is thrown:

```javascript
WriteConcernError({
   "code" : 64,
   "errmsg" : "waiting for replication timed out",
   "errInfo" : {
     "wtimeout" : true,
     "writeConcern" : { 
       "w" : "majority",
       "wtimeout" : 100,
       "provenance" : "getLastErrorDefaults"
     }
   }
})
```
