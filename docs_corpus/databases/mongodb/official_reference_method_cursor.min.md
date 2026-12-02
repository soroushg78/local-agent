=============================

# cursor.min() (mongosh method)

## Definition

.. method:: cursor.min()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specifies the *inclusive* lower bound for a specific index in order
   to constrain the results of
   `~db.collection.find()`. `~cursor.min()` provides a
   way to specify lower bounds on compound key indexes.

   The `~cursor.min()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``indexBounds``
   
        - document
   
        - The inclusive lower bound for the index keys.
          
          
   

   The ``indexBounds`` parameter has the following prototype form:

   .. code-block:: javascript

      { field1: <min value>, field2: <min value2>, fieldN:<min valueN> }

.. seealso::

   `~cursor.max()`

`~cursor.min()` exists primarily to support the
`~bin.mongos` process.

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

## Behaviors

### Interaction with Index Selection

Because `~cursor.min()` requires an index on a
field, and forces the query to use this index, you may prefer
the `$gte` operator for the query if
possible. Consider the following example:

```javascript
db.products.find( { _id: { $in: [ 6, 7 ] } } ).min( { price: Decimal128("1.39") } ).hint( { price: 1 } )
```

The query will use the index on the ``price`` field, even if
the index on ``_id`` may be better.

### Index Bounds

If you use `~cursor.min()` with `~cursor.max()` to
specify a range:

- the index bounds specified in `~cursor.min()` and
  `~cursor.max()` must both refer to the keys of the same index.

- the bound specified by `~cursor.max()` must be greater than
  the bound specified by `~cursor.min()`.

### ``min()`` without ``max()``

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

Unless the `~db.collection.find()` query is an equality condition on 
the ``_id`` field ``{ _id: <value> }``, you must explicitly specify the 
index with the `~cursor.hint()` method to run `~cursor.min()`.
   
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

- Using the ordering of the ``{ item: 1, type: 1 }`` index,
  `~cursor.min()` limits the query to the documents
  that are at or above the index key bound of ``item`` equal to
  ``apple`` and ``type`` equal to ``jonagold``, as in the following:

  .. code-block:: javascript

     db.products.find().min( { item: 'apple', type: 'jonagold' } ).hint( { item: 1, type: 1 } )

  The query returns the following documents:

  .. code-block:: javascript

     { "_id" : 3, "item" : "apple", "type" : "jonagold", "price" : Decimal128("1.29") }
     { "_id" : 4, "item" : "apple", "type" : "jonathan", "price" : Decimal128("1.29") }
     { "_id" : 5, "item" : "apple", "type" : "mcintosh", "price" : Decimal128("1.29") }
     { "_id" : 7, "item" : "orange", "type" : "cara cara", "price" : Decimal128("2.99") }
     { "_id" : 10, "item" : "orange", "type" : "navel", "price" : Decimal128("1.39") }
     { "_id" : 9, "item" : "orange", "type" : "satsuma", "price" : Decimal128("1.99") }
     { "_id" : 8, "item" : "orange", "type" : "valencia", "price" : Decimal128("0.99") }

- Using the ordering of the index ``{ price: 1 }``, `~cursor.min()` limits the query to the documents that are at or
  above the index key bound of ``price`` equal to ``1.39`` and
  `~cursor.max()` limits the query to the documents
  that are below the index key bound of ``price`` equal to ``1.99``:

  .. note::

     The bound specified by `~cursor.max()` must be greater than the 
     bound specified by `~cursor.min()`.

  .. code-block:: javascript

      db.products.find().min( { price: Decimal128("1.39") } ).max( { price:  Decimal128("1.99") } ).hint( { price: 1 } )

  The query returns the following documents:

  .. code-block:: javascript

     { "_id" : 10, "item" : "orange", "type" : "navel", "price" : Decimal128("1.39") }
