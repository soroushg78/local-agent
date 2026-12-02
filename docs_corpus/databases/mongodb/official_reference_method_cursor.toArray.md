=================================

# cursor.toArray() (mongosh method)

.. method:: cursor.toArray()

   .. include:: /includes/fact-mongosh-shell-method.rst

   The `~cursor.toArray()` method returns an array that
   contains all the documents from a cursor. The method iterates
   completely the cursor, loading all the documents into RAM and
   exhausting the cursor.

   :returns: An array of documents.

Consider the following example that applies `~cursor.toArray()`
to the cursor returned from the `~db.collection.find()` method:

```javascript
var allProductsArray = db.products.find().toArray();

if (allProductsArray.length > 0) { printjson (allProductsArray[0]); }
```

The variable ``allProductsArray`` holds the array of documents returned by
`~cursor.toArray()`.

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
