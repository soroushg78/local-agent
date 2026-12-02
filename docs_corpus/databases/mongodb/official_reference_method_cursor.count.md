===============================

# cursor.count() (mongosh method)

## Definition

.. method:: cursor.count()

   .. include:: /includes/fact-mongosh-shell-method.rst

   .. note::

      MongoDB drivers deprecate their respective cursor and collection 
      ``count()`` APIs in favor of new APIs that corresponds to 
      ``countDocuments()`` and ``estimatedDocumentCount()``. For the 
      specific API names for a given driver, see the driver API 
      documentation.

   Counts the number of documents referenced by a cursor. Append the
   `~cursor.count()` method to a
   `~db.collection.find()` query to return the number of
   matching documents. The operation does not perform the query but
   instead counts the results that would be returned by the query.

   The `~cursor.count()` method has the following
   prototype form:

   .. code-block:: javascript

      db.collection.find(<query>).count()

   The `~cursor.count()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``applySkipLimit``
   
        - boolean
   
        - Optional. `~bin.mongosh` ignores any value you set for
          this option. The value defaults to ``true``. 

          The option specifies whether to consider the effects of the
          `cursor.skip()` and `cursor.limit()` methods
          in the count. By default, the `~cursor.count()` method 
          ignores the effects of the `cursor.skip()` and
          `cursor.limit()`. You must set ``applySkipLimit`` to
          ``true`` to consider the effect of these methods. 
          
          The legacy `~bin.mongo` shell, which is now
          deprecated, used your setting for this option.

   MongoDB also provides an equivalent `db.collection.count()`
   as an alternative to the ``db.collection.find(<query>).count()``
   construct.

   MongoDB supports the use of `~cursor.hint()` with
   `~cursor.count()`. See `count-method-hint` for an
   example.

   .. seealso::

      `cursor.size()`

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

.. _count-cursor-behavior-query-predicate:

### Inaccurate Counts Without Query Predicate

When you call `~cursor.count()` on a
`~db.collection.find()` operation which does not specify a query
predicate, the `~cursor.count()` method can return inaccurate
document counts. These `~cursor.count()` methods return results
based on the collection's metadata, which may result in an approximate
count. In particular,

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
`~cursor.count()` and `db.collection.count()` in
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

## Examples

The following are examples of the `~cursor.count()` method.

### Count All Documents

The following operation counts the number of all documents in the
``orders`` collection:

```javascript
db.orders.find().count()
```

### Count Documents That Match a Query

The following operation counts the number of the documents in the
``orders`` collection with the field ``ord_dt`` greater than ``new
Date('01/01/2012')``:

```javascript
db.orders.find( { ord_dt: { $gt: new Date('01/01/2012') } } ).count()
```

### Limit Documents in Count

The following operation counts the number of the documents in the
``orders`` collection with the field ``ord_dt`` greater than ``new
Date('01/01/2012')`` *taking into account* the effect of the
``limit(5)``:

```javascript
db.orders.find( { ord_dt: { $gt: new Date('01/01/2012') } } ).limit(5).count(true)
```

.. _count-method-hint:

### Specify the Index to Use

The following operation uses the index named ``"status_1"``, which has
the index key specification of ``{ status: 1 }``, to return a count of
the documents in the ``orders`` collection with the field ``ord_dt``
greater than ``new Date('01/01/2012')`` and the ``status`` field is
equal to ``"D"``:

```javascript
db.orders.find(
   { ord_dt: { $gt: new Date('01/01/2012') }, status: "D" }
).hint( "status_1" ).count()
```
