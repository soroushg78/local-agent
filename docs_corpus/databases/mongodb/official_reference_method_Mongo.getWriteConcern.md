========================================

# Mongo.getWriteConcern() (mongosh method)

## Definition

.. method:: Mongo.getWriteConcern()

   :returns: The current :term:`write concern` for the :method:`Mongo()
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
db.getMongo().getWriteConcern()
```

This operation returns a document with the following values:

```javascript
{ w: <value>, wtimeout: <number>, j: <boolean> }
```

The fields are: 

## Example

To return the current write concern, enter the following:

```javascript
db.getMongo().getWriteConcern()
```

When a write concern is specified using
`Mongo.setWriteConcern()`, the output of
``Mongo.getWriteConcern()`` is similar to:

```javascript
WriteConcern { w: 2, wtimeout: 1000, j: true }
```

The ``Mongo.getWriteConcern()`` command returns an empty line if no
write concern has been specified. 

.. seealso::

   - `~Mongo.setWriteConcern()`
