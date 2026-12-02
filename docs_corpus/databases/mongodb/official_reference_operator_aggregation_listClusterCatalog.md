===================

# $listClusterCatalog

## Definition

.. pipeline:: $listClusterCatalog

.. versionadded:: 8.0.10

> **Note:** 

   The ``$listClusterCatalog`` aggregation stage is unsupported and is not
   guaranteed to be stable in a future release. Don't build
   functionality that relies on a specific output format of this stage,
   since the output may change in a future release.
  
The ``$listClusterCatalog`` aggregation stage outputs information 
for collections in a cluster, including names and creation options.

``$listClusterCatalog`` must be the first stage in
the pipeline.

You must call this stage against a database. When you run this stage
against the :term:`admin database`, it returns information
about all collections in the cluster. When you run it against any
other database, it returns information about all collections within
that database.

## Syntax

The stage has the following syntax:

```javascript
{ 
   $listClusterCatalog: {
      shards: true,
      balancingConfiguration: true
   }
 }
```

The ``$listClusterCatalog`` stage takes a document with the
following optional fields:

## Output

``$listClusterCatalog`` returns a document per collection. Each document
can contain the following fields:

```javascript
{
    "ns" : <string>,
    "db" : <string>,
    "type" : <string>,
    "idIndex" : <document>,
    "options" : <document>,
    "info" : <document>,
    "sharded" : <boolean>,
    "shardKey" : <document>,
    "shards" : [<string>],
    "balancingEnabled" : <boolean>,
    "balancingEnabledReason" : <document>,
    "autoMergingEnabled" : <boolean>,
    "chunkSize" : <int>
 }
```

The following table contains information about the fields
that ``$listClusterCatalog`` returns:

## Restrictions

If you execute this command against the ``admin`` database, you
need the :authaction:`listClusterCatalog` privilege action, which is
included in the :authrole:`clusterMonitor` role.

To run this command against a specific database, you need
the :authaction:`listCollections` privilege action, which is included in the 
:authrole:`read` role.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      List Information from All Collections

      The following example returns default information
      from all collections in the ``sample_mflix`` database:

      .. code-block:: bash

        use sample_mflix

        db.aggregate([
          {
            $listClusterCatalog: {}
          }
        ])

      When you run this example, it returns an array containing
      a document for each collection in the ``sample_mflix``
      database. Each of these documents contains the
      default fields described in the preceding table:

      .. code-block:: json

        [
          {
            ns: "sample_mflix.movies",
            db: "sample_mflix",
            type: "collection",
            idIndex: { v: 2, key: { _id: 1 }, name: '_id' },
            options: { ... },
            sharded: false,
            info: {
                readOnly: false,
                uuid: new UUID("6c46c8b9-4999-4213-bcef-9a36b0cff228")
            }
          },
          {
            ns: "sample_mflix.comments",
            db: "sample_mflix",
            type: "collection",
            options: { ... },
            sharded: true,
            info: {
                readOnly: true,
                uuid: new UUID("6c448eb9-4090-4213-bbaf-9a36bb7fc98e")
            }
            shardKey: { _id: 1}
          },
          ...
        ]

      Balancing Configuration

      You can return the default fields and information about
      the balancing configuration for all collections in a
      database with sharded collections.

      The following example returns balancing configurations
      for the ``sample_mflix`` database:

      .. code-block:: bash
        
        use sample_mflix

        db.aggregate([
          {
            $listClusterCatalog: {
              balancingConfiguration: true
            }
          }
        ])

      The preceding example returns an array containing a document
      for each collection. Each of these documents contains the
      default fields along with the ``balancingEnabled``, 
      ``balancingEnabledReason``, ``autoMergingEnabled``, and 
      ``chunkSize`` fields for sharded collections. The following code provides
      an example of this output:

      .. code-block:: json

        [
          {
            ns: "sample_mflix.movies",
            db: "sample_mflix",
            type: "collection",
            idIndex: { v: 2, key: { _id: 1 }, name: '_id' },
            options: { ... },
            sharded: false,
            ...
          },
          {
            ns: "sample_mflix.comments",
            db: "sample_mflix",
            type: "collection",
            sharded: true,
            shardKey: { _id: 1},
            balancingEnabled: true,
            balancingEnabledReason: {
              enableBalancing: true,
              allowMigrations: false
            },
            autoMergingEnabled: false,
            chunkSize: 256,
            ...
          },
          ...
        ]

   .. tab::
      :tabid: nodejs
      
      .. include:: /includes/driver-examples/node/aggregation/sample-mflix.rst

      To use the {+node-driver-full+} to add a ``$listClusterCatalog`` stage to
      an aggregation pipeline, include the ``$listClusterCatalog`` operator in a
      pipeline object.

      List Information from All Collections in a Database

      The following example creates a pipeline stage that returns information
      for all collections in the ``sample_mflix`` database. The example then
      runs the pipeline:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listClusterCatalog
         :end-before: //end listClusterCatalog
         :language: javascript
         :dedent: 2   

      List Information from All Collections in a Cluster

      The following example creates a pipeline stage that returns information
      for all collections in a cluster. The example then runs the pipeline:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listClusterCatalogAdmin
         :end-before: //end listClusterCatalogAdmin
         :language: javascript
         :dedent: 2   

      Balancing Configuration
      
      The following example creates a pipeline that includes balancing
      information in the return documents for all collections in the
      ``sample_mflix`` database. The example then runs the pipeline:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listSpecCC
         :end-before: //end listSpecCC
         :language: javascript
         :dedent: 2
