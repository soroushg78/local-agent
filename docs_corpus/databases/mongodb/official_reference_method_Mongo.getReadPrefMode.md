========================================

# Mongo.getReadPrefMode() (mongosh method)

.. method:: Mongo.getReadPrefMode()

   :returns: The current :term:`read preference` mode for the
             `Mongo()` connection object.

   See `/core/read-preference` for an introduction to read
   preferences in MongoDB. Use `~Mongo.getReadPrefMode()` to
   return the current read preference mode, as in the following
   example:

   .. code-block:: javascript

      db.getMongo().getReadPrefMode()

   Use the following operation to return and print the current read
   preference mode:

   .. code-block:: javascript

      print(db.getMongo().getReadPrefMode());

   This operation will return one of the following read preference
   modes:

   - :readmode:`primary`
   - :readmode:`primaryPreferred`
   - :readmode:`secondary`
   - :readmode:`secondaryPreferred`
   - :readmode:`nearest`

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. seealso::

   - `/core/read-preference`
   - `~cursor.readPref()`
   - `~Mongo.setReadPref()`
   - `~Mongo.getReadPrefTagSet()`
