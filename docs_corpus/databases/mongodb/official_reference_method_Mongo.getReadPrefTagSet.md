==========================================

# Mongo.getReadPrefTagSet() (mongosh method)

.. method:: Mongo.getReadPrefTagSet()

   :returns: The current :term:`read preference` tag set for the
             `Mongo()` connection object.

   See `/core/read-preference` for an introduction to read
   preferences and tag sets in MongoDB. Use
   `~Mongo.getReadPrefTagSet()` to return the current read
   preference tag set, as in the following example:

   .. code-block:: javascript

      db.getMongo().getReadPrefTagSet()

   Use the following operation to return and print the current read
   preference tag set:

   .. code-block:: javascript

      printjson(db.getMongo().getReadPrefTagSet());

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
