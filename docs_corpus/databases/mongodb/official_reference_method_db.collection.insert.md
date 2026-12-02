=======================================

# db.collection.insert() (mongosh method)

> **Note:** Deprecated ``mongosh`` Method

   This method is deprecated in `~bin.mongosh`. For alternative
   methods, see `compatibility`.

## Definition

.. method:: db.collection.insert()

   Inserts a document or documents into a collection.

   :returns:
   
   - A `writeresults-insert` object for single inserts.

   - A `bulkwriteresults-insert` object for bulk inserts.

## Syntax

``db.collection.insert()`` has the following
syntax:

```javascript
db.collection.insert(
   <document or array of documents>,
   {
      writeConcern: <document>,
      ordered: <boolean>
   }
)
```

### Parameters

## Behaviors

.. _insert-wc:

### Write Concern

The ``insert()`` method uses the
`insert` command, which uses the default :doc:`write concern
</reference/write-concern>`. To specify a different write concern,
include the write concern in the options parameter.

### Collection and ``_id`` Field Creation

.. |method| replace:: ``insert()``

If the collection does not exist, then |method| creates the collection.

If the document to insert does not specify an :term:`_id` field, then `~bin.mongod`
adds the ``_id`` field and assigns a unique
`ObjectId` for the document. Most
drivers create an ObjectId and insert the ``_id`` field, but the
`~bin.mongod` will create and populate the ``_id`` if the driver or
application does not.

If the document contains an ``_id`` field, the ``_id`` value must be
unique within the collection to avoid duplicate key error.

### Transactions

### Collection Creation in Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``insert()``

### Oplog Entries

If an ``insert()`` operation successfully inserts a document,
the operation adds an entry on the :term:`oplog` (operations log).
If the operation fails, the operation does not add an entry on the
oplog. 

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
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-without-id.snippet.insert-without-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-without-id-output.sh
   :language: javascript
```

Because the inserted document does not include ``_id``,
`~bin.mongod` creates and adds the ``_id`` field and
assigns it a unique `ObjectId` value.

The ``ObjectId`` values are specific to the machine and time when the
operation is run. As such, your values may differ from those in the
example.

### Insert a Document Specifying an ``_id`` Field

The following example specifies the ``_id`` field in the document
inserted into the ``movies`` collection. The value of ``_id`` must
be unique within the collection to avoid a duplicate key error.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-with-id.snippet.insert-with-id.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-with-id-output.sh
   :language: javascript
```

### Insert Multiple Documents

The following example performs a bulk insert by passing an array of
documents to ``insert()``. By default, MongoDB performs an *ordered*
insert. With *ordered* inserts, if an error occurs during an insert
of one of the documents, MongoDB returns on error without processing
the remaining documents in the array.

The first document specifies an ``_id`` field. Because the second
and third documents do not contain an ``_id`` field,
`~bin.mongod` creates and adds the ``_id`` field for those
documents during the insert:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-multiple.snippet.insert-multiple.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.insert/insert-multiple-output.sh
   :language: javascript
```

### Perform an Unordered Insert

The following example performs an *unordered* insert of three
documents. With *unordered* inserts, if an error occurs during an
insert of one of the documents, MongoDB continues to insert the
remaining documents in the array.

```javascript
db.movies.insert(
   [
     { _id: 20, title: "2001: A Space Odyssey", year: 1968 },
     { _id: 21, title: "A Clockwork Orange", year: 1971 },
     { _id: 22, title: "The Shining", year: 1980 }
   ],
   { ordered: false }
)
```

### Override Default Write Concern

The following operation to a replica set specifies a :doc:`write concern
</reference/write-concern>` of ``w: 2`` with a ``wtimeout`` of 5000
milliseconds. This operation either returns after the write propagates
to both the primary and one secondary, or times out after 5 seconds.

```javascript
db.movies.insert(
    { title: "The Revenant", year: 2015 },
    { writeConcern: { w: 2, j: true, wtimeout: 5000 } }
)
```

.. _writeresults-insert:

## WriteResult

When passed a single document, ``insert()`` returns a `WriteResult` object.

### Successful Results

Upon success, the returned ``WriteResult`` object contains information 
on the number of documents inserted:

```javascript
WriteResult({ "nInserted" : 1 })
```

### Write Concern Errors

If ``insert()`` encounters write
concern errors, the results include the
:data:`WriteResult.writeConcernError` field:

```javascript
WriteResult({
  "nInserted" : 1,
  "writeConcernError"({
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

### Errors Unrelated to Write Concern

If ``insert()`` encounters a non-write
concern error, the results include the :data:`WriteResult.writeError`
field:

```javascript
WriteResult({
   "nInserted" : 0,
   "writeError" : {
      "code" : 11000,
      "errmsg" : "insertDocument :: caused by :: 11000 E11000 duplicate key error index: test.foo.$_id_  dup key: { : 1.0 }"
   }
})
```

.. _bulkwriteresults-insert:

## BulkWriteResult

When passed an array of documents, ``insert()``
returns a `BulkWriteResult()` object.
