===========================================

# db.collection.updateMany() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/v5.2/fundamentals/crud/write-operations/modify/#update
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/write-update-documents/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/write-operations/modify/#update-operations
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_update_many.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/current/write/update/#update-many-documents
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/write/update/#update-many-documents
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/write-operations/modify/#update-documents
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/write-operations/modify/#update
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/write/update/
      :id: php

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongo-scala-driver/org/mongodb/scala/MongoCollection.html#updateMany(filter:org.mongodb.scala.bson.conversions.Bson,update:org.mongodb.scala.bson.conversions.Bson):org.mongodb.scala.SingleObservable[org.mongodb.scala.result.UpdateResult]
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/fundamentals/crud/write-operations/modify/#update
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/write/update/#update-many-documents
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Contextual/Mongo.html#update_all-instance_method
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/write-operations/change/#update-documents
      :id: rust

## Definition

.. method:: db.collection.updateMany(filter, update, options)

   .. |dbcommand| replace:: `update` command
   
   Updates all documents that match the specified filter for a
   collection.

## Compatibility

.. |operator-method| replace:: ``db.collection.updateMany()``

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

The ``updateMany()`` method has the following form:

```javascript
db.collection.updateMany(
   <filter>,
   <update>,
   {
     upsert: <boolean>,
     writeConcern: <document>,
     collation: <document>,
     arrayFilters: [ <filterdocument1>, ... ],
     hint:  <document|string>,
     let: <document>,
     maxTimeMS: <int>,
     bypassDocumentValidation: <boolean>
   }
)
```

### Parameters

The ``updateMany()`` method takes the following
parameters:

.. _updateMany-returns:

### Returns

The method returns a document that contains:
      
- A boolean ``acknowledged`` as ``true`` if the operation ran with 
  :term:`write concern` or ``false`` if write concern was disabled
 
- ``matchedCount`` containing the number of matched documents

- ``modifiedCount`` containing the number of modified documents

- ``upsertedId`` containing the ``_id`` for the upserted document

- ``upsertedCount`` containing the number of upserted documents

## Access Control

On deployments running with :setting:`~security.authorization`, the
user must have access that includes the following privileges:

- :authaction:`update` action on the specified collection(s).

- :authaction:`find` action on the specified collection(s).

- :authaction:`insert` action on the specified collection(s) if the
  operation results in an upsert.

The built-in role :authrole:`readWrite` provides the required
privileges.

## Behavior

``updateMany()`` finds all documents in the collection that match the 
``filter`` and applies modifications specified by the ``update`` 
parameter.

``updateMany()`` modifies each document individually. Each 
document write is an :term:`atomic operation`, but ``updateMany()`` 
as a whole is *not* atomic. If your use case requires atomicity of 
writes to multiple documents, use `transactions`.

If a single document update fails, all document updates written before 
the failure are retained, but any remaining matching documents are *not* 
updated. For details on this behavior, see `multi-update-failures`.

.. seealso::

   `updateMany-sharded-collection` for more information about 
   ``updateMany()`` behavior in sharded collections.

### Limitations

- ``updateMany()`` should only be used for :term:`idempotent` 
  operations.

### Upsert

If ``upsert: true`` and no documents match the ``filter``, 
``db.collection.updateMany()`` creates a new 
document based on the ``filter`` and ``update`` parameters.

If you specify ``upsert: true`` on a sharded collection, you must
include the full shard key in the ``filter``. For information about
``db.collection.updateMany()`` behavior in sharded collections, see
`updateMany-sharded-collection`.

See 
`updateMany-example-update-multiple-documents-with-upsert`.

.. _updateMany-behavior-update-expressions:

### Update with an Update Operator Expressions Document

For the modification specification, the
``db.collection.updateMany()`` method can accept a document that
only contains `update operator` expressions to
perform.

For example:

```javascript
db.collection.updateMany( 
   <query>,
   { $set: { status: "D" }, $inc: { quantity: 2 } },
   ...
)
```

.. _updateMany-behavior-aggregation-pipeline:

### Update with an Aggregation Pipeline

The ``db.collection.updateMany()`` method can accept an 
`aggregation pipeline` 
``[ <stage1>, <stage2>, ... ]`` that specifies the modifications to 
perform. The pipeline can consist of the following stages:

- `$addFields` and its alias `$set`

- `$project` and its alias `$unset`

- `$replaceRoot` and its alias `$replaceWith`

Using the aggregation pipeline allows for a more expressive update
statement, such as expressing conditional updates based on current
field values or updating one field using the value of another field(s).

For example:

```javascript
db.collection.updateMany( 
   <query>,
   [ 
      { $set: { status: "Modified", comments: [ "$misc1", "$misc2" ] } }, 
      { $unset: [ "misc1", "misc2" ] } 
   ]
   ...
)
```

> **Note:** 

   .. include:: /includes/set-aggregation-versus-update.rst

For examples, see `updateMany-example-agg`.

.. _updateMany-capped-collections:

### Capped Collections

.. _updateMany-timeseries-collection:

### Time Series Collections

The ``updateMany()`` method is available for
:term:`time series collections <time series collection>` starting in
MongoDB 5.1. 

Update commands must meet the following requirements:

- You can only match on the ``metaField`` field value.
- You can only modify the ``metaField`` field value.
- Your update document can only contain :ref:`update operator
  <update-operators>` expressions.
- Your update command must not limit the number of documents to be
  updated. Set ``multi: true`` or use the
  `~db.collection.updateMany()` method. 
- Your update command must not set `upsert: true`.

.. _updateMany-sharded-collection:

### Sharded Collections

``updateMany()`` exhibits the following behaviors when used with 
sharded collections:

- ``updateMany()`` operations that include ``upsert: true`` must 
  include the full shard key in the ``filter``.

- If you attempt to run ``updateMany()`` during a 
  `sharding-chunk-migration` or a 
  `shard key value update`, the operation can 
  miss documents in some scenarios. To ensure all documents are updated, 
  use idempotent updates and rerun the command until no further updates 
  are applied. For more information on idempotent updates with 
  ``updateMany()``, see `updateMany-example-idempotent`.

.. |method| replace:: ``updateMany()``

- If |method| is run outside a transaction, operations that target more 
  than one shard broadcast the operation to all shards in the cluster. 

- If |method| is run inside a transaction, operations that target more
  than one shard only target the relevant shards.

### Explainability

``updateMany()`` is not compatible with
`db.collection.explain()`.

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``db.collection.updateMany()``

### Oplog Entries

``updateMany()`` adds an entry to the :term:`oplog` (operations log) 
for each successfully updated document. If no documents are updated,
``updateMany()`` does not add entries to the oplog.

.. _updateMany-method-examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. _updateMany-example-idempotent:

### Idempotent Updates

The ``sample_mflix.movies`` collection contains movies with IMDB ratings. 
This :term:`idempotent` update does the following operations:

- matches all movies with IMDB ratings less than 3.0
- increments those ratings by 0.5
- sets a ``ratingBoosted`` field to ``true``

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/idempotent.js
   :language: javascript
   :category: usage example

``updateMany()`` modifies the matching movie documents individually. The 
individual document updates are atomic operations, but the ``updateMany()`` 
operation as a whole is not atomic.

If the operation fails to update all matched documents, you can safely rerun 
an idempotent command until no additional documents match the specified filter. 
In this case, each document's ``imdb.rating`` field is only updated one time 
regardless of how many times it is retried because the command is idempotent.

.. _updateMany-example-update-multiple-documents:

### Update Multiple Documents

The ``sample_mflix.movies`` collection contains movies with a
``num_mflix_comments`` field.

The following operation finds all movies with more than 100 comments and adds a
``popular`` flag to those movies:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/update-multiple.js
   :language: javascript
   :category: usage example

.. _updateMany-example-agg:

### Update with Aggregation Pipeline

``db.collection.updateMany()`` can use an aggregation pipeline to express
a more complex update, such as a conditional update based on current
field values. For the supported pipeline stages, see
`updateMany-behavior-aggregation-pipeline`.

### Example 1: Update with Aggregation Pipeline Using Existing Fields

The following example uses the aggregation pipeline to modify a field
using the values of the other fields in the document.

This pipeline: 
   
- combines the IMDB and Tomatoes viewer ratings into a new ``combinedRatings`` array field
- sets the ``ratingsUpdated`` field
- removes the original ``imdb.rating`` and ``tomatoes.viewer.rating`` fields for all 
  matching documents

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/aggregation-pipeline-1.js
   :language: javascript
   :category: usage example

> **Note:** 

   .. include:: /includes/set-aggregation-versus-update.rst

First Stage
   The `$set` stage:

   - creates a new array field ``combinedRatings`` whose elements are the current
     content of the ``imdb.rating`` and ``tomatoes.viewer.rating`` fields 

   - sets the field ``ratingsUpdated`` to the value of the aggregation
     variable :variable:`NOW`.

Second Stage
   The `$unset` stage removes the ``imdb.rating`` and 
   ``tomatoes.viewer.rating`` fields.

After the command, matching movies from the 2010s have a ``combinedRatings``
array with both rating values and a timestamp.
   

### Example 2: Update with Aggregation Pipeline Using Existing Fields Conditionally

Using an aggregation pipeline, you can update movies from the 2010s with a
calculated combined rating score (averaging IMDB and Tomatoes viewer ratings)
and assign a letter grade based on that score.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/aggregation-pipeline-2.js
   :language: javascript
   :category: usage example

> **Note:** 

   .. include:: /includes/set-aggregation-versus-update.rst

First Stage
   The `$set` stage:

   - calculates a new field ``combinedScore`` based on the average of the
     ``imdb.rating`` and ``tomatoes.viewer.rating`` fields. See :group:`$avg` 
     for more information on the ``$avg`` aggregation operator and 
     `$trunc` for more information on the ``$trunc`` truncate 
     aggregation operator.
     
   - sets the field ``scoreUpdated`` to the value of the aggregation
     variable :variable:`NOW`.
   

Second Stage
   The `$set` stage calculates a new field ``ratingGrade`` based on
   the ``combinedScore`` field calculated in the previous stage. See
   `$switch` for more information on the ``$switch``
   aggregation operator.

After the command, matching movies have a combined score and letter grade.
      
.. seealso::

   `/tutorial/update-documents-with-aggregation-pipeline`

.. _updateMany-example-update-multiple-documents-with-upsert:

### Update Multiple Documents with Upsert

The following operation updates all movies released after 2020 and
directed by Christopher Nolan:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/upsert.js
   :language: javascript
   :category: usage example

In this example, since no documents match the filter, and ``upsert`` is
``true``, ``updateMany`` inserts a new document with a
generated ``_id`` and the equality conditions from the ``filter``, and
the ``update`` modifiers.

.. _updateMany-example-update-with-write-concern:

### Update with Write Concern

Given a three member replica set, the following operation specifies a 
``w`` of ``majority`` and ``wtimeout`` of ``100``:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/write-concern.js
   :language: javascript
   :category: usage example

If the acknowledgment takes longer than the ``wtimeout`` limit, MongoDB throws
an exception. 

The following table explains the possible values of
``errInfo.writeConcern.provenance``:

### Specify Collation

The following operation uses a case-insensitive collation to match
movies with the genre "drama" with any combination of lowercase and uppercase. 

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/collation.js
   :language: javascript
   :category: usage example

.. _updateMany-arrayFilters:

### Specify ``arrayFilters`` for an Array Update Operations

### Update Elements Match ``arrayFilters`` Criteria

Add a ``ratings`` array to some movies by combining their various
rating scores:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/array-filters-setup.js
   :language: javascript
   :category: usage example

To update all ratings that are greater than or equal to ``100`` in the
``ratings`` array, use the filtered positional operator
:update:`$[\<identifier\>]` with the ``arrayFilters`` option:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/array-filters-1.js
   :language: javascript
   :category: usage example

After the operation, all rating values greater than or equal to 100
in the ``ratings`` arrays are set to 100.

### Update Specific Elements of an Array of Documents

Add a ``ratingDetails`` array to movies with individual rating sources:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/array-filters-2-setup.js
   :language: javascript
   :category: usage example

To modify the value of the ``weight`` field to 10 for all elements in the
``ratingDetails`` array where the score is greater than or equal to ``8``,
use the filtered positional operator :update:`$[\<identifier\>]` with
``arrayFilters``:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/array-filters-2.js
   :language: javascript
   :category: usage example

After the operation, all rating sources with scores less than or equal to 8 have their weight set to 10.

.. _ex-update-many-hint:

### Specify ``hint`` for Update Operations

Create the following index on the collection:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/hint-setup.js
   :language: javascript
   :category: usage example

The following update operation explicitly hints to use the index ``{
rated: 1 }``:

> **Note:** 

   If you specify an index that does not exist, the operation errors.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/hint.js
   :language: javascript
   :category: usage example

To see if the hinted index is used, run the `$indexStats` pipeline:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.updateMany/hint-indexstats.js
   :language: javascript
   :category: usage example

### Write Concern Errors in Sharded Clusters

.. |cmd| replace:: ``db.collection.updateMany()``

.. versionchanged:: 8.1.2

When |cmd| executes on :program:`mongos` in a sharded cluster, a ``writeConcernError`` is 
always reported in the response, even when one or more other errors occur. 
In previous releases, other errors sometimes caused |cmd| to not report write concern errors.

For example, if a document fails validation, triggering a ``DocumentValidationFailed`` error,
and a write concern error also occurs, both the ``DocumentValidationFailed`` error and the 
``writeConcernError`` are returned in the top-level field of the response.

.. _updateMany-example-user-roles-system-variable:

### User Roles and Document Updates

Starting in MongoDB 7.0, you can use the new :variable:`USER_ROLES`
system variable to return user `roles`.

The example in this section shows updates to fields in a collection
containing medical information. The example reads the current user roles
from the ``USER_ROLES`` system variable and only performs the updates if
the user has a specific role.

To use a system variable, add ``$$`` to the start of the variable name.
Specify the ``USER_ROLES`` system variable as ``$$USER_ROLES``.

The example creates these users:

- ``James`` with a ``Billing`` role.
- ``Michelle`` with a ``Provider`` role.

Perform the following steps to create the roles, users, and collection:

.. procedure::
   :style: normal

   .. step:: Create the roles

      Create roles named ``Billing`` and ``Provider`` with the required
      privileges and resources.

      Run:

      .. code-block:: javascript

         db.createRole( { role: "Billing", privileges: [ { resource: { db: "test",
            collection: "medicalView" }, actions: [ "find" ] } ], roles: [ ] } )
         db.createRole( { role: "Provider", privileges: [ { resource: { db: "test",
            collection: "medicalView" }, actions: [ "find" ] } ], roles: [ ] } )

   .. step:: Create the users

      Create users named ``James`` and ``Michelle`` with the required
      roles.

      .. code-block:: javascript

         db.createUser( {
            user: "James",
            pwd: "js008",
            roles: [
               { role: "Billing", db: "test" }
            ]
         } )

         db.createUser( {
            user: "Michelle",
            pwd: "me009",
            roles: [
               { role: "Provider", db: "test" }
            ]
         } )

   .. step:: Create the collection

      Run:

      .. code-block:: javascript

         db.medical.insertMany( [
            {
               _id: 0,
               patientName: "Jack Jones",
               diagnosisCode: "CAS 17",
               creditCard: "1234-5678-9012-3456"
            },
            {
               _id: 1,
               patientName: "Mary Smith",
               diagnosisCode: "ACH 01",
               creditCard: "6541-7534-9637-3456"
            }
         ] )

Log in as as ``Michelle``, who has the ``Provider`` role, and perform an
update:

.. procedure::
   :style: normal

   .. step:: Log in as ``Michelle``

      .. include:: /includes/user-roles-system-variable-example-login-michelle.rst

   .. step:: Perform update

      .. include:: /includes/user-roles-system-variable-update-many-example.rst

The previous example uses `$setIntersection` to return
documents where the intersection between the ``"Provider"`` string and
the user roles from ``$$USER_ROLES.role`` is not empty. ``Michelle`` has
the ``Provider`` role, so the update is performed.

Next, log in as as ``James``, who does not have the ``Provider`` role,
and attempt to perform the same update:

.. procedure::
   :style: normal

   .. step:: Log in as ``James``

      .. include:: /includes/user-roles-system-variable-example-login-james.rst

   .. step:: Attempt to perform update

      .. include:: /includes/user-roles-system-variable-update-many-example.rst

The previous example does not update any documents.
