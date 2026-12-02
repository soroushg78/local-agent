========================================

# Mongo.setWriteConcern() (mongosh method)

## Definition

.. method:: Mongo.setWriteConcern()

   Sets the :term:`write concern` for the :method:`Mongo()
   <db.getMongo()>` connection object.

   See the `write-concern` for an introduction to write concerns
   in MongoDB.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

The command takes the following form:

```javascript
db.getMongo().setWriteConcern( { w: <value>, j: <boolean>, wtimeout: <number> } )
```

The fields are: 

## Example

In the following example:

- Two `~bin.mongod` or `~bin.mongod` instances must
  acknowledge writes.
- There is a ``1`` second timeout to wait for write acknowledgments.

```javascript
db.getMongo().setWriteConcern( { w: 2, wtimeout: 1000 } )
```

.. seealso::

   - `~Mongo.getWriteConcern()`
