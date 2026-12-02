=============================

# cursor.max() (mongosh method)

## Definition

.. method:: cursor.max()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specifies the *exclusive* upper bound for a specific index in order
   to constrain the results of
   `~db.collection.find()`. `~cursor.max()` provides a
   way to specify an upper bound on compound key indexes.

### Parameters

The `~cursor.max()` method has the following parameter:

   

The ``indexBounds`` parameter has the following prototype form:

```javascript
{ field1: <max value>, field2: <max value2> ... fieldN:<max valueN> }
```

The fields correspond to *all* the keys of a particular index *in
order*. 

.. seealso::

   `~cursor.min()`

`~cursor.max()` exists primarily to support the
`~bin.mongos` (sharding) process.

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

### Interaction with Index Selection

Because `~cursor.max()` requires an index on a field,
and forces the query to use this index, you may prefer the
`$lt` operator for the query if possible. Consider the
following example:

```javascript
db.products.find( { _id: { $in: [ 6, 7 ] } } ).max( { price: Decimal128("1.39") } ).hint( { price: 1 } )
```

The query will use the index on the ``price`` field, even if
the index on ``_id`` may be better.

### Index Bounds

If you use `~cursor.max()` with `~cursor.min()` to
specify a range:

- the index bounds specified in `~cursor.min()` and
  `~cursor.max()` must both refer to the keys of the same index.

- the bound specified by `~cursor.max()` must be greater than
  the bound specified by `~cursor.min()`.

### ``max()`` without ``min()``

The `~cursor.min()` and `~cursor.max()` methods
indicate that the system should avoid normal query planning. They
construct an index scan where the index bounds are explicitly specified
by the values given in `~cursor.min()` and
`~cursor.max()`.

> **Note:** 

   If one of the two boundaries is not specified, the query plan will be
   an index scan that is unbounded on one side. This may degrade performance
   compared to a query containing neither operator, or one that uses both
   operators to more tightly constrain the index scan.

## Example

> **Note:** 

   You must explicitly specify the particular index with the 
   `~cursor.hint()` method to run `~cursor.max()` with the 
   following exception: you do not need to hint if the 
   `~db.collection.find()` query is an equality condition on the 
   ``_id`` field ``{ _id: <value> }``.

For the examples below, create a sample collection named ``products`` that holds the
following documents:

```javascript
db.products.insertMany([
   { "_id" : 1, "item" : "apple", "type" : "honey crisp", "price" : Decimal128("1.99") },
   { "_id" : 2, "item" : "apple", "type" : "fuji", "price" : Decimal128("1.99") },
   { "_id" : 3, "item" : "apple", "type" : "jonagold", "price" : Decimal128("1.29") },
   { "_id" : 4, "item" : "apple", "type" : "jonathan", "price" : Decimal128("1.29") },
   { "_id" : 5, "item" : "apple", "type" : "mcintosh", "price" : Decimal128("1.29") },
   { "_id" : 6, "item" : "apple", "type" : "cortland", "price" : Decimal128("1.29") },
   { "_id" : 7, "item" : "orange", "type" : "cara cara", "price" : Decimal128("2.99") },
   { "_id" : 9, "item" : "orange", "type" : "satsuma", "price" : Decimal128("1.99") },
   { "_id" : 8, "item" : "orange", "type" : "valencia", "price" : Decimal128("0.99") },
   { "_id" : 10, "item" : "orange", "type" : "navel", "price" : Decimal128("1.39") }
])
```

Create the following indexes for the collection:

```javascript
db.products.createIndexes( [
   { "item" : 1, "type" : 1 },
   { "item" : 1, "type" : -1 },
   { "price" : 1 } 
] )
```

- Using the ordering of ``{ item: 1, type: 1 }`` index,
  `~cursor.max()` limits the query to the documents
  that are below the bound of ``item`` equal to ``apple`` and
  ``type`` equal to ``jonagold``:

  .. code-block:: javascript

     db.products.find().max( { item: 'apple', type: 'jonagold' } ).hint( { item: 1, type: 1 } )

  The query returns the following documents:

  .. code-block:: javascript

   { "_id" : 6, "item" : "apple", "type" : "cortland", "price" : Decimal128("1.29") }
   { "_id" : 2, "item" : "apple", "type" : "fuji", "price" : Decimal128("1.99") }
   { "_id" : 1, "item" : "apple", "type" : "honey crisp", "price" : Decimal128("1.99") }

- Using the ordering of the index ``{ price: 1 }``, `~cursor.max()` 
  limits the query to the documents that are below
  the index key bound of ``price`` equal to ``Decimal128("1.99")`` and
  `~cursor.min()` limits the query to the documents
  that are at or above the index key bound of ``price`` equal to
  ``Decimal128("1.39")``:

  .. note::

     The bound specified by `~cursor.max()` must be greater than 
     the bound specified by `~cursor.min()`.

  .. code-block:: javascript

     db.products.find().min( { price: Decimal128("1.39") } ).max( { price:  Decimal128("1.99") } ).hint( { price: 1 } )

  The query returns the following documents:

  .. code-block:: javascript

     { "_id" : 10, "item" : "orange", "type" : "navel", "price" : Decimal128("1.39") }
