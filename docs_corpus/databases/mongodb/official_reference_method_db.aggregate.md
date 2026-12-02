===============================

# db.aggregate() (mongosh method)

## Definition

.. method:: db.aggregate()

   Runs a specified admin/diagnostic pipeline which does not require an 
   underlying collection. For aggregations on collection data, see
   `db.collection.aggregate()`.

   .. |dbcommand| replace:: `aggregate` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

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

## Syntax

The `db.aggregate()` method has the following syntax:

```javascript
db.aggregate( [ <pipeline> ], { <options> } )
```

> **Note:** 

   `db.aggregate()` can accept the pipeline stages as separate
   arguments instead of as elements in an array. If you do
   not specify the ``pipeline`` as an array, you cannot specify the
   ``options`` parameter.

The ``pipeline`` parameter is an array of stages to execute. 
The pipeline must start with a compatible stage that does 
not require an underlying collection, such as `$currentOp` 
or `$listLocalSessions`.

The ``options`` document can contain the following fields:

       

   * - ``allowDiskUse``
     - boolean
     - Optional. Enables writing to temporary files. When set to ``true``, aggregation
       operations write data to the :file:`_tmp` subdirectory in the
       :setting:`~storage.dbPath` directory. See
       `example-aggregate-method-external-sort` for an example.
       
       .. include:: /includes/extracts/4.2-changes-usedDisk.rst
       

   * - ``cursor``
     - document
     - Optional. Specifies the *initial* batch size for the cursor. The value of the ``cursor``
       field is a document with the field ``batchSize``. See
       `example-aggregate-method-initial-batch-size` for syntax and an example.

   * - ``maxTimeMS``
     - non-negative integer
     - Optional. Specifies a time limit in milliseconds for processing
       operations on a cursor. If you do not specify a value for maxTimeMS,
       operations do not time out. A value of ``0`` explicitly
       specifies the default unbounded behavior.
       
       MongoDB terminates operations that exceed their allotted time limit
       using the same mechanism as `db.killOp()`. MongoDB only
       terminates an operation at one of its designated :term:`interrupt 
       points <interrupt point>`.
       

   * - ``bypassDocumentValidation``
     - boolean
     - Optional. Applicable only if you specify the `$out` or `$merge` aggregation
       stages.
       
       Enables `db.collection.aggregate` to bypass schema validation
       during the operation. This lets you insert documents that do not
       meet the validation requirements.

   * - ``readConcern``
     - document
     - Optional. Specifies the :term:`read concern`.
       
       .. include:: /includes/fact-readConcern-syntax.rst
       
       .. include:: /includes/fact-readConcern-option-description.rst
       
       .. include:: /includes/extracts/4.2-changes-out-linearizable.rst
       
       .. include:: /includes/extracts/4.2-changes-linearizable-merge-restriction.rst
       

   * - ``collation``
     - document
     - Optional. 
       
       .. include:: /includes/extracts/collation-option.rst

   * - ``hint``
     - string or document
     - Optional. The index to use for the aggregation. The index is on the initial
       collection/view against which the aggregation is run.
       
       Specify the index either by the index name or by the index
       specification document.
       
       :gold:`IMPORTANT:` The ``hint`` does not apply to `$lookup` and
       `$graphLookup` stages.
       

   * - ``comment``
     - string
     - Optional. Users can specify an arbitrary string to help trace the operation 
       through the database profiler, currentOp, and logs.
       

   * - ``writeConcern``
     - document
     - Optional. A document that expresses the `write concern`
       to use with the `$out` or `$merge` stage. 
       
       Omit this parameter to use the default write concern with the `$out` or
       `$merge` stage.
                    

## Example

.. _admin-pipeline-currentOp:

### Pipeline with ``$currentOp``

The following example runs a pipeline with two stages. The first stage 
runs the `$currentOp` operation and the second stage filters the
results of that operation. 

```javascript
use admin
db.aggregate( [ { 
   $currentOp : { allUsers: true, idleConnections: true } }, { 
   $match : { shard: "shard01" } 
   }
] )
```
