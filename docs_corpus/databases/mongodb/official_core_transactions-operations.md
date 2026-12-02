.. _transactions-operations-ref:

# Transactions and Operations

MongoDB provides the ability to use transactions across multiple operations,
collections, databases, documents, and shards.

## Operations Supported in Multi-Document Transactions

.. _transactions-operations-crud:

### CRUD Operations

The following read/write operations are allowed in transactions:

       

   * - `db.collection.find()`
     - `find`
     - 

   * - | `db.collection.deleteMany()`
       | `db.collection.deleteOne()`
       | `db.collection.remove()`

     - `delete`
     - 

   * - | `db.collection.findOneAndDelete()`
       | `db.collection.findOneAndReplace()`
       | `db.collection.findOneAndUpdate()`

     - `findAndModify`

     - If the update or replace operation is run with ``upsert: true`` on a 
       non-existing collection, the collection is implicitly created.

       For more details, see `transactions-operations-ddl`.

   * - | `db.collection.insertMany()`
       | `db.collection.insertOne()`

     - `insert`

     - If run on a non-existing collection, the collection is implicitly 
       created.
       
       For more details, see `transactions-operations-ddl`.

   * - | `db.collection.updateOne()`
       | `db.collection.updateMany()`
       | `db.collection.replaceOne()`

     - `update`

     - If run on a non-existing collection, the collection is implicitly 
       created.

       For more details, see `transactions-operations-ddl`.

   * - | `db.collection.bulkWrite()`
       | Various `bulk-operation-methods`
     - 
     - If run on a non-existing collection, the collection is implicitly 
       created.
       
       For more details, see `transactions-operations-ddl`.

> **Note:** Updates to Shard Key Values

   You can update a document's shard key value (unless the shard key
   field is the immutable ``_id`` field) by issuing single-document
   update / findAndModify operations either in a transaction or as a
   `retryable write`. For details, see
   `update-shard-key`.

.. _transactions-operations-count:

### Count Operation

.. _transactions-operations-distinct:

### Distinct Operation

.. _transactions-operations-ddl:

### Administration Operations

You can create collections and indexes in transactions. For details, see
`transactions-create-collections-indexes`. The collections used in a 
transaction can be in different databases.

> **Note:** 

  .. include:: /includes/extracts/transactions-cross-shard-collection-restriction.rst

You can create collections and indexes inside a :ref:`distributed 
transaction <transactions-create-collections-indexes>` if the
transaction is :red:`not` a cross-shard write transaction.

.. _transactions-operations-ddl-explicit:

### Explicit Create Operations

> **Note:** 

   For explicit creation of a collection or an index inside a
   transaction, the transaction read concern level must be
   :readconcern:`"local"`.

For more information on creating collections and indexes in a
transaction, see `transactions-create-collections-indexes`.

.. _transactions-operations-ddl-implicit:  

### Implicit Create Operations

You can also implicitly create a collection through the following write
operations against a :red:`non-existing` collection:

For other CRUD operations allowed in transactions, see
`transactions-operations-crud`.

For more information on creating collections and indexes in a
transaction, see `transactions-create-collections-indexes`.

### Informational Operations

.. _transactions-operations-ref-restricted:

## Restricted Operations

The following operations are not allowed in transactions:

- Creating new collections in cross-shard write transactions. For
  example, if you write to an existing collection in one shard and
  implicitly create a collection in a different shard, MongoDB cannot
  perform both operations in the same transaction.

- :ref:`Explicit creation of collections
  <transactions-operations-ddl-explicit>`, e.g.
  `db.createCollection()` method, and indexes, e.g.
  `db.collection.createIndexes()` and
  `db.collection.createIndex()` methods, when using a read
  concern level other than :readconcern:`"local"`.

- The `listCollections` and `listIndexes`
  commands and their helper methods.

- Other non-CRUD and non-informational operations, such as
  `createUser`, `getParameter`,
  `count` and their helpers.

- Parallel operations. To update multiple namespaces concurrently, consider 
  using the `bulkWrite` command instead.

- Writes to `capped` collections.

- Using read concern :readconcern:`"snapshot"` when reading
  from a `capped` collection.
  (Starting in MongoDB 5.0)

- Reads/writes to collections in the ``config``, ``admin``, or ``local`` 
  databases.

- Writes to ``system.*`` collections.

- Using ``explain`` or similar commands to return the supported operation's 
  query plan.

- Calling `getMore` on cursors created outside of a transaction, 
  or calling `getMore` outside of a transaction on cursors created 
  within a transaction.

- Specifying the `killCursors` command as the first operation 
  in a `transaction`.

  .. note::

    If you run the ``killCursors`` command within a
    transaction, the server immediately stops the specified
    cursors. It does **not** wait for the transaction to commit.

.. seealso::

   `txn-prod-considerations-ddl`
