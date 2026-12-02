=================================================

# db.collection.getShardLocation() (mongosh method)

## Definition

.. method:: db.collection.getShardLocation()

   .. versionadded:: 8.1

   Returns a document containing the shards where the collection is
   located and whether the collection is sharded.

   .. important:: ``mongosh`` Method

      This page documents a `~bin.mongosh` method. This is *not*
      the documentation for database commands or language-specific
      drivers.
      
      The ``getShardLocation()`` method is a wrapper for the
      `$listClusterCatalog` aggregation stage.

## Output

The ``getShardLocation()`` method returns a document with the following
fields:

If you run the method on an unsharded deployment:

- The ``shards`` array is empty.
- The ``sharded`` field is ``false``.

## Compatibility

This method is available in deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

```javascript
db.<collection>.getShardLocation()
```

## Examples

### Sharded Collection

The following example shows the shards that contain the data in the
``sample_mflix.movies`` collection:

```javascript
.. input::
   :language: javascript

   use sample_mflix

   db.movies.getShardLocation()

.. output::
   :language: javascript

   { shards: [ 'shard01', 'shard02' ], sharded: true }
```

### Unsharded Collection on a Sharded Cluster

If you run the command on a sharded cluster but the collection is not
sharded, the ``sharded`` field is ``false`` and the ``shards`` array
only contains the ``config`` shard:

```javascript
.. input::
   :language: javascript

   use sample_mflix

   db.movies.getShardLocation()

.. output::
   :language: javascript

   { shards: [ 'config' ], sharded: false }
```

### Unsharded Deployment

If you run the command on an unsharded deployment, the ``sharded`` field
is ``false`` and the ``shards`` array is empty:

```javascript
.. input::
   :language: javascript

   use sample_mflix

   db.movies.getShardLocation()

.. output::
   :language: javascript

   { shards: [], sharded: false }
```
