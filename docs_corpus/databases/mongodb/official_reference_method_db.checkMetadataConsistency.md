==============================================

# db.checkMetadataConsistency() (mongosh method)

## Definition

.. method:: db.checkMetadataConsistency(options)

   Performs a series of consistency checks on sharding metadata for the cluster 
   or database.   This method returns a cursor with either all or a batch of
   the inconsistency results found.

   .. |dbcommand| replace:: `checkMetadataConsistency` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   Run this method after major maintenance operations, such as upgrades and
   downgrades, or to check if the cluster metadata is inconsistent or
   corrupted due to bugs in previous releases of MongoDB.

   .. include:: /includes/inconsistency-type/index-note

   By default, the method checks sharding metadata for the given database.
   If run on the ``admin`` database, it instead checks sharding metadata
   for the entire cluster.

   For more information on the inconsistencies this method searches for,
   see `inconsistency-types`.

   :returns: This method returns a cursor with a ``documents`` array, 
      which contains a document for each inconsistency found in 
      the sharding metadata.

## Compatibility

This method is available in deployments hosted in the following environments: 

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

> **Note:** 

   The ``checkMetadataConsistency`` helper is executable only when connecting to
   ``mongos``. ``mongod`` does not support this method. 

## Syntax

The `db.checkMetadataConsistency` method has the following syntax:

```javascript
db.checkMetadataConsistency( { <options> } )
```

The ``options`` document can take the following fields and values:

## Example

### Perform a Consistency Check on the Database

To perform consistency checks on a database, call the 
``db.checkMetadataConsistency()`` method:

```javascript
.. input::
   :language: javascript

   use library
   db.checkMetadataConsistency()

.. output::
   :language: json

   {
      cursorHasMore: false,
      documents: [
         {
            type: "MisplacedCollection",
            description: "Unsharded collection found on shard different from database primary shard",
            details: {
               namespace: "library.authors",
               shard: "shard02",
               localUUID: new UUID("1ad56770-61e2-48e9-83c6-8ecefe73cfc4")
            }
         }
      ],
   }
```

Perform Consistency Checks on the Cluster

To perform consistency checks on a cluster, call the 
``db.checkMetadataConsistency()`` method from the ``admin`` database:

```javascript
.. input::
   :language: javascript

   use admin
   db.checkMetadataConsistency()

.. output::
   :language: json

   {
      cursorHasMore: false,
      documents: [
         {
            type: "MisplacedCollection",
            description: "Unsharded collection found on shard different from database primary shard",
            details: {
               namespace: "library.authors",
               shard: "shard02",
               localUUID: new UUID("1ad56770-61e2-48e9-83c6-8ecefe73cfc4")
            }
         }
      ],
   }
```
