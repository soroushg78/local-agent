.. _collection-update:

# db.collection.update() (mongosh method)

> **Note:** Deprecated ``mongosh`` Method

   This method is deprecated in `~bin.mongosh`. For alternative
   methods, see `compatibility`.

## Definition

.. method:: db.collection.update(query, update, options)

   Modifies an existing document or documents in a collection. The
   method can modify specific fields of an existing document or documents
   or replace an existing document entirely, depending on the
   `update parameter`.

   By default, the ``db.collection.update()`` method updates a
   **single** document. Include the option `multi: true`
   to update all documents that match the query criteria.

## Compatibility

.. |operator-method| replace:: ``db.collection.update()``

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

.. versionchanged:: 5.0

The ``db.collection.update()`` method has the following form:

```javascript
db.collection.update(
   <query>,
   <update>,
   {
     upsert: <boolean>,
     multi: <boolean>,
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

.. _update-parameters:

### Parameters

The ``db.collection.update()`` method takes the following
parameters:

### Returns

The method returns a `writeresults-update` document that contains
the status of the operation.

## Access Control

On deployments running with :setting:`~security.authorization`, the
user must have access that includes the following privileges:

- :authaction:`update` action on the specified collection(s).

- :authaction:`find` action on the specified collection(s).

- :authaction:`insert` action on the specified collection(s) if the
  operation results in an upsert.

The built-in role :authrole:`readWrite` provides the required
privileges.

.. _update-behavior:

## Behavior

### Limitations

If you set ``multi: true``, use the ``update()`` method only for 
:term:`idempotent` operations.

### Using ``$expr`` in an Update with ``Upsert``

Attempting to use the :manual:`$expr </reference/operator/query/expr/>` 
operator with the upsert flag set to ``true`` generates an error.

.. _update-sharded-collection:

### Sharded Collections

To use ``db.collection.update()`` with ``multi: false`` on a
sharded collection, you must include an exact match on the ``_id``
field or target a single shard (such as by including the shard key).

When the ``db.collection.update()`` performs update operations
(and not document replacement operations),
``db.collection.update()`` can target multiple shards.

.. seealso::

   `~db.collection.findAndModify()`

### Replace Document Operations on a Sharded Collection

Replace document operations attempt to target a single shard, first by using 
the query filter. If the operation cannot target a single shard by the query 
filter, it then attempts to target by the replacement document.

In earlier versions, the operation attempts to target using the
replacement document.

.. _method-update-sharded-upsert:

### ``upsert`` on a Sharded Collection

For a ``db.collection.update()`` operation that includes
`upsert: true` and is on a sharded collection, you
must include the full shard key in the ``filter``:

- For an update operation.

- For a replace document operation.

.. _method-update-shard-key-modification:

### Shard Key Modification

You can update a document's shard key value unless the shard key field is the 
immutable ``_id`` field. 

To modify the **existing** shard key value with
``db.collection.update()``:

- You :red:`must` run on a `~bin.mongos`. Do :red:`not`
  issue the operation directly on the shard.

- You :red:`must` run either in a :ref:`transaction
  <transactions>` or as a :ref:`retryable write
  <retryable-writes>`.

- You :red:`must` specify ``multi: false``.

- You :red:`must` include an equality :ref:`query filter
  <update-query>` on the full shard key.

> **Note:** 

   .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

See also `method-update-sharded-upsert`.

.. _method-update-missing-shard-key:

### Missing Shard Key

Documents in a sharded collection can be
`missing the shard key fields`. To use
``db.collection.update()`` to set the document's
**missing** shard key, you :red:`must` run on a
`~bin.mongos`. Do :red:`not` issue the operation directly on
the shard.

In addition, the following requirements also apply:

> **Note:** 

   .. include:: /includes/extracts/missing-shard-key-equality-condition-abridged.rst

See also:

- `method-update-sharded-upsert`

- `shard-key-missing`

### Transactions

### Upsert within Transactions

### Write Concerns and Transactions

.. |operation| replace:: ``db.collection.update()``

.. _update-method-examples:
.. _update-behavior-operator-expressions-document:
.. _multi-parameter:
.. _example-update-specific-fields:
.. _example-update-replace-fields:
.. _update-behavior-replacement-document:

### Oplog Entries

If a ``db.collection.update()`` operation successfully updates one or
more documents, the operation adds an entry on the :term:`oplog`
(operations log). If the operation fails or does not find any documents
to update, the operation does not add an entry on the oplog. 

### Upsert with Dotted ``_id`` Query

When you execute an `~db.collection.update()` with ``upsert:
true`` and the query matches no existing document, MongoDB will refuse
to insert a new document if the query specifies conditions on the
``_id`` field using `dot notation`.

.. end-short-description

This restriction ensures that the order of fields embedded in the
``_id`` document is well-defined and not bound to the order specified in
the query.

If you attempt to insert a document in this way, MongoDB raises an
error.

.. _update-with-unique-indexes:
.. _retryable-update-upsert:
.. _upsert-duplicate-key-error:

### Upsert with Duplicate Values

Upserts can create duplicate documents, unless there is a
`unique index` to prevent duplicates.

If all ``db.collection.update()`` operations finish the query phase before any
client successfully inserts data, **and** there is no unique index on
the ``name`` field, each ``db.collection.update()`` operation may result in an
insert, creating multiple documents with ``name: Andy``.

A unique index on the ``name`` field ensures that only one document
is created. With a unique index in place, the multiple ``db.collection.update()``
operations now exhibit the following behavior:

- Exactly one ``db.collection.update()`` operation successfully inserts a new
   document.

- Other ``db.collection.update()`` operations either update the newly-inserted
   document or fail due to a unique key collision.
   
   For other ``db.collection.update()`` operations to update the
   newly-inserted document, **all** of the following conditions must
   be met:

   - The target collection has a unique index that would cause a
      duplicate key error.

   - The update operation is not ``updateMany`` or ``multi`` is
      ``false``.

   - The update match condition is either:

     - A single equality predicate. For example ``{ "fieldA" : "valueA" }``

     - A logical AND of equality predicates. For example ``{ "fieldA" :
       "valueA", "fieldB" : "valueB" }``

   - The fields in the equality predicate match the fields in the
      unique index key pattern.

   - The update operation does not modify any fields in the
      unique index key pattern.

.. seealso::

   `$setOnInsert`

.. _update-arrayFilters:

### Array Update Operations

In the update document, use the :update:`$[\<identifier\>]` filtered positional
operator to define an identifier, which you then reference in the array filter
documents. You cannot have an array filter document for an identifier if the
identifier is not included in the update document.

The ``<identifier>`` must begin with a lowercase letter and contain only
alphanumeric characters.

You can include the same identifier multiple times in the update document;
however, for each distinct identifier (``$[identifier]``) in the update
document, you must specify **exactly one** corresponding array filter document.
That is, you cannot specify multiple array filter documents for the same
identifier. However, you can specify compound conditions on the same identifier
in a single filter document

> **Note:** 

   ``arrayFilters`` is not available for updates that use an
   aggregation pipeline.

.. _writeresults-update:

## WriteResult

### Successful Results

The ``db.collection.update()`` method returns a
`WriteResult` object that contains the status of the operation.
Upon success, the `WriteResult` object contains the number of
documents that matched the query condition, the number of documents
inserted by the update, and the number of documents modified.

.. seealso::

   - :data:`WriteResult.nMatched`
   - :data:`WriteResult.nUpserted`
   - :data:`WriteResult.nModified`

### Write Concern Errors

If the ``db.collection.update()`` method encounters write
concern errors, the results include the
:data:`WriteResult.writeConcernError` field.

The following table explains the possible values of
``WriteResult.writeConcernError.provenance``:

### Errors Unrelated to Write Concern

If the ``db.collection.update()`` method encounters a non-write
concern error, the results include the :data:`WriteResult.writeError`
field.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

.. _example-update-upsert:
.. _upsert-parameter:
.. _upsert-behavior:

### Insert a New Document if No Match Exists (``Upsert``)

When you specify the option `upsert: true`:

- If document(s) match the query criteria,
  ``db.collection.update()`` performs an update.

- If no document matches the query criteria,
  ``db.collection.update()`` inserts a *single* document.

  .. note::

     If multiple, identical :term:`upserts <upsert>` are issued at
     roughly the same time, it is possible for
     ``update()`` used with :ref:`upsert: true
     <update-upsert>` to create duplicate documents. See
     `update-with-unique-indexes` for more information.

If you specify ``upsert: true`` on a sharded collection, you must
include the full shard key in the ``filter``. For additional
``db.collection.update()`` behavior on a sharded collection, see
`update-sharded-collection`.

The following tabs showcase a variety of uses of the ``upsert`` modifier
with ``update()``.

.. _update-behavior-agg-pipeline:
.. _update-example-agg:

### Update with Aggregation Pipeline

The ``db.collection.update()`` method can accept an 
`aggregation pipeline` 
``[ <stage1>, <stage2>, ... ]`` that specifies the modifications to 
perform. The pipeline can consist of the following stages:

- `$addFields` and its alias `$set`

- `$project` and its alias `$unset`

- `$replaceRoot` and its alias `$replaceWith`

Using the aggregation pipeline allows for a more expressive update
statement, such as expressing conditional updates based on current
field values or updating one field using the value of another field(s).

### Modify a Field Using the Values of the Other Fields in the Document

The following example creates a ``displayTitle`` field that combines the movie's
title and year with an aggregation pipeline that performs these operations:

- creates a ``displayTitle`` field by concatenating the ``title`` and ``year`` 
  fields

- sets a ``lastModified`` timestamp

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/modify-with-field.js
   :language: javascript
   :category: usage example

.. seealso::

   `updates-agg-pipeline`

### Perform Conditional Updates Based on Current Field Values

The following example updates movies released in 2015 to calculate a combined
rating score from IMDB and Tomatoes ratings, and assign a grade based on the
score.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/conditional-updates.js
   :language: javascript
   :category: usage example

> **Note:** 

   The ``$set`` used in the pipeline refers to the aggregation stage
   `$set`, and not the update operators `$set`.

The `$set` stage:

- calculates a new field ``combinedScore`` by averaging the IMDB rating 
  (scaled by 10) and Tomatoes viewer rating (scaled by 10), then 
  rounding to one decimal place. See :group:`$avg`, 
  `$multiply`, and `$round` for more information.

- sets the field ``lastUpdate`` to the value of the aggregation
  variable :variable:`NOW`. 

- assigns a letter grade based on the ``combinedScore`` using the
  `$switch` operator.

.. seealso::

   `updates-agg-pipeline`

### Specify ``arrayFilters`` for Array Update Operations

### Update Elements Match ``arrayFilters`` Criteria

To update all array elements which match a specified criteria, use the
`arrayFilters` parameter.

The following example updates all movies that have ``"English"`` in their 
``languages`` array. The operation replaces ``"English"`` with ``"EN"``. 

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/arrayfilters-match.js
   :language: javascript
   :category: usage example

### Update Specific Elements of an Array Using Pattern Matching

You can also use the `arrayFilters`
parameter with the filtered positional operator to update specific 
array elements that match a pattern.

The following example uses "The Godfather" movie from the existing collection,
which has a ``writers`` array. The operation updates only the writers whose
names contain "screenplay" by appending a suffix.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/pattern-matching.js
   :language: javascript
   :category: usage example

The operation targets "The Godfather" document and updates only array 
elements matching the filter criteria. After the operation, the writers
who worked on the screenplay have " - UPDATED" appended.

.. _ex-update-hint:

### Specify ``hint`` for Update Operations

The ``hint`` option specifies which index MongoDB uses for the update
operation. Specify an index to ensure a consistent query plan when you
update multiple documents. This example uses the existing ``movies``
collection from the sample_mflix database.

First, create an index on the ``year`` field:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/create-index.js
   :language: javascript
   :category: usage example

The following update operation explicitly `hints` to
use the ``{ year: 1 }`` index to update all movies from 2010-2015:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/hint.js
   :language: javascript
   :category: usage example

> **Note:** 

   If you specify an index that does not exist, the operation errors.   

To see the index used, run `explain` on the operation:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/explain.js
   :language: javascript
   :category: usage example

The `db.collection.explain().update()`
does not modify the documents.

.. _db.collection.update-let-example:

### Use Variables in ``let``

.. |let-option| replace:: `let`

.. versionadded:: 5.0

To define variables that you can access elsewhere in the command, use
the |let-option| option.

> **Note:** 

   To filter results using a variable, you must access the variable
   within the `$expr` operator.

The example:

- Defines two variables in the ``let`` option: ``targetTitle`` (set to "The Matrix") 
  and ``newTitle`` (set to "The Matrix Reloaded")

- Uses ``$expr`` in the query filter to compare the document's ``title`` field 
  against the ``$$targetTitle`` variable

- Uses an aggregation pipeline with ``$set`` to update the ``title`` field to 
  the value of ``$$newTitle``

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/let.js
   :language: javascript
   :category: usage example

.. _example-update-write-concern:

### Override Default Write Concern

The following operation to a replica set specifies a :ref:`write concern
<write-concern>` of ``w: 2`` with a ``wtimeout`` of 5000
milliseconds. This operation either returns after the write propagates
to both the primary and one secondary, or times out after 5 seconds.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/write-concern.js
   :language: javascript
   :category: usage example

The operation successfully completes after the write is acknowledged by the
primary and at least one secondary, as specified by ``w: 2``.

### Write Concern Errors in Sharded Clusters

.. |cmd| replace:: ``db.collection.update()``

.. versionchanged:: 8.1.2

When |cmd| executes on :program:`mongos` in a sharded cluster, a ``writeConcernError`` is 
always reported in the response, even when one or more other errors occur. 
In previous releases, other errors sometimes caused |cmd| to not report write concern errors.

For example, if a document fails validation, triggering a ``DocumentValidationFailed`` error,
and a write concern error also occurs, both the ``DocumentValidationFailed`` error and the 
``writeConcernError`` are returned in the top-level field of the response.

.. _example-update-collation:

### Specify Collation

This operation updates all movies with titles that start with
``night`` and uses ``strength: 1`` for case-insensitive comparison:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.update/collation.js
   :language: javascript
   :category: usage example
