======================================

# db.collection.count() (mongosh method)

## Definition

.. method:: db.collection.count(query, options)

   .. |dbcommand| replace:: `count` command

   Returns the count of documents that would match a
   `~db.collection.find()` query for the collection or view,
   without performing the find operation.

   .. note::

      MongoDB drivers deprecate their respective cursor and collection 
      ``count()`` APIs in favor of new APIs for ``countDocuments()`` 
      and ``estimatedDocumentCount()``. For the specific API names 
      for a given driver, see the driver documentation.

## Compatibility

.. |command| replace:: method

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

The ``db.collection.count()`` method has the following form:

```javascript
db.collection.count(query, options)
```

### Parameters

This method takes the following parameters:

## Fields

The ``options`` document contains the following fields:

   
   * - ``maxTimeMS``
   
     - integer
   
     - Optional. The maximum amount of time to allow the query to run.
          
          
   
   * - ``readConcern``
   
     - string
   
     - Optional. Specifies the :term:`read concern`. The default level is
       :readconcern:`"local"`.
          
       .. include:: /includes/usage-read-concern-majority.rst
          
       .. include:: /includes/fact-count-readConcern.rst
          
          
   
   * - ``collation``
   
     - document
   
     - Optional. 
          
       .. include:: /includes/extracts/collation-option.rst
          
          
   

``count()`` is equivalent to the
``db.collection.find(query).count()`` construct.

.. seealso::

   - `cursor.count()`
   - `db.collection.estimatedDocumentCount()`
   - `db.collection.countDocuments()`

## Behavior

.. _count-method-behavior-query-predicate:

### Inaccurate Counts Without Query Predicate

Without a query predicate, ``count()`` returns
results based on the collection's metadata, which may result in an
incorrect count. In particular,

- On a sharded cluster, the resulting count will not correctly
  filter out :term:`orphaned documents <orphaned document>`.

- After an unclean shutdown or :ref:`file copy based initial sync
  <replica-set-initial-sync-file-copy-based>`, the count may be
  incorrect.

For counts based on collection metadata, see also
`collStats pipeline stage with the count`
option.

### Count and Transactions

You cannot use `count` and shell helpers
`cursor.count()` and ``count()`` in
`transactions`.

For details, see :ref:`Transactions and Count Operations
<transactions-ops-count>`.

### Sharded Clusters

### Index Use

Consider a collection with the following index:

```javascript
{ a: 1, b: 1 }
```

When performing a count, MongoDB can return the count using only the
index if:

- the query can use an index,

- the query only contains conditions on the keys of the index, *and*

- the query predicates access a single contiguous range of index keys.

For example, the following operations can return the count using only
the index:

```javascript
db.collection.find( { a: 5, b: 5 } ).count()
db.collection.find( { a: { $gt: 5 } } ).count()
db.collection.find( { a: 5, b: { $gt: 10 } } ).count()
```

If, however, the query can use an index but the query predicates do not
access a single contiguous range of index keys or the query also
contains conditions on fields outside the index, then in addition to
using the index, MongoDB must also read the documents to return the
count.

```javascript
db.collection.find( { a: 5, b: { $in: [ 1, 2, 3 ] } } ).count()
db.collection.find( { a: { $gt: 5 }, b: 5 } ).count()
db.collection.find( { a: 5, b: 5, c: 5 } ).count()
```

In such cases, during the initial read of the documents, MongoDB pages
the documents into memory such that subsequent calls of the same count
operation will have better performance.

.. _collection-count-accuracy-shutdown:

### Accuracy after Unexpected Shutdown

.. |cmd| replace:: ``count()``
.. |opt| replace:: count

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

> **Note:** 
   This loss of accuracy only applies to ``count()``
   operations that do *not* include a query predicate.

.. |operation| replace:: ``count()``

### Client Disconnection

## Examples

### Count all Documents in a Collection

To count all documents in the ``orders`` collection:

```javascript
db.orders.count()
```

The equivalent operation is:

```javascript
db.orders.find().count()
```

### Count all Documents that Match a Query

Count documents in the ``orders`` collection where ``ord_dt``
is greater than ``new Date('01/01/2012')``:

```javascript
db.orders.count( { ord_dt: { $gt: new Date('01/01/2012') } } )
```

The equivalent operation is:

```javascript
db.orders.find( { ord_dt: { $gt: new Date('01/01/2012') } } ).count()
```
