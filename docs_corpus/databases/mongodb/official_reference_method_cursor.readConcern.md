=====================================

# cursor.readConcern() (mongosh method)

## Definition

.. method:: cursor.readConcern(level)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specify a :term:`read concern` for the `db.collection.find()`
   method.

   The `~cursor.readConcern()` method has the following form:

   .. code-block:: javascript

      db.collection.find().readConcern(<level>)

   The `~cursor.readConcern()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``level``
   
        - string
   
        - :term:`Read concern <read concern>` level.
          
          .. include:: /includes/fact-readConcern-option-description.rst
          
          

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

## Considerations

### Read Your Own Writes

You can use `causally consistent sessions` to read your own 
writes, if the writes request acknowledgment.

### Linearizable Read Concern Performance

```javascript
db.restaurants.find( { _id: 5 } ).readConcern("linearizable").maxTimeMS(10000)
```

.. seealso::

   `/reference/read-concern`
