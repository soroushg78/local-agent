=================================

# cursor.tryNext() (mongosh method)

.. method:: cursor.tryNext()

   .. include:: /includes/fact-mongosh-shell-method.rst

   :returns: The next document in the cursor returned by the
             `db.collection.find()` method or ``null``.
             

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

``cursor.tryNext()`` is a special case of the `cursor.next()`
method that returns the next element in the iteration if available or
else ``null``.
