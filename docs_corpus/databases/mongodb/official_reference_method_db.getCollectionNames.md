========================================

# db.getCollectionNames() (mongosh method)

## Definition

.. method:: db.getCollectionNames()

   Returns an array containing the names of all collections and
   `views` in the current database, or if running
   with access control, the names of the collections according to user's
   privilege. For details, see `db.collectionnames-access`.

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

.. _db.collectionnames-access:

## Required Access

## Behavior

### Client Disconnection

.. |operation| replace:: `db.getCollectionNames()`

### Replica Set Member State Restriction

.. |operations| replace:: `listCollections`

## Example

The following returns the names of all collections in the ``records``
database:

```javascript
use records
db.getCollectionNames()
```

The method returns the names of the collections in an array:

```javascript
[ "employees", "products", "mylogs", "system.indexes" ]
```
