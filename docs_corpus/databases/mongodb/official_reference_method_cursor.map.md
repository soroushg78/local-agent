=============================

# cursor.map() (mongosh method)

.. method:: cursor.map(function)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Applies a ``function`` to each document visited by the cursor and
   collects the return values from successive applications of the
   ``function`` into a ``Cursor`` object.

   The `cursor.map()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``function``
   
        - function
   
        - A function to apply to each document visited by the cursor.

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

`cursor.map()` returns a ``Cursor`` object. Note that
``.map()`` only converts the type, it does not create a new cursor. You
can convert the ``Cursor`` object to an ``Array`` with ``.toArray()``.  

## Examples

These examples refer to the products collection:

```javascript
db.products.insertMany([ 
   { _id: 1, name: 'widget', price: 10.89 },
   { _id: 2, name: 'thing', price: 11.24 },
   { _id: 3, name: 'moppet', price: 8 },
   { _id: 4, name: 'cosa', price: 24.19 }
])
```

### Return a Value From a Collection

Get the product names.

```javascript
db.products.find().map( function(p) { return p.name; } ) ;
```

### Return Results as an ``Array``

Calculate a discounted sale price and return the results as an array. 

```javascript
var salePrices = db.products.find().map( function(p) { return p.price * .9 } ).toArray() ;
```

Confirm that the output is an ``Array``

```javascript
salePrices.constructor.name
```

.. seealso::

   `cursor.forEach()` for similar functionality.
