.. _csfle-reference-automatic-encryption-supported-operations:

# Supported Operations for Automatic Encryption

This page documents the specific commands, query operators, update
operators, aggregation stages, and aggregation expressions supported by
drivers configured for automatic {+csfle+}.

.. _csfle-commands-supported-automatic-encryption:

## Supported Read and Write Commands

Drivers using automatic {+csfle+} support the following commands:

- `aggregate`
- `count`
- `delete`
- `distinct`
- `explain`
- `find`
- `findAndModify`
- `insert`
- `update`

For any supported command, drivers return an error if the command uses
an unsupported operator, aggregation stage, or aggregation expression.
For a complete list of the supported operators, stages, and expressions,
see the following sections of this page:

- `Supported Query Operators`
- `Supported Update Operators`
- `Supported Aggregation Stages`
- `Supported Aggregation Expressions`

The following commands do not require automatic encryption. Drivers
configured for automatic {+csfle+} pass these commands directly to the
`~bin.mongod`:

- `getMore` [#]_
- `authenticate`
- `hello`
- `logout`
- `abortTransaction`
- `commitTransaction`
- `endSessions`
- `startSession`
- `create`
- `createIndexes`
- `drop`
- `dropDatabase`
- `dropIndexes`
- `killCursors`
- `listCollections`
- `listDatabases`
- `listIndexes`
- `renameCollection`
- `ping`

Issuing any other `command` through a driver
configured for automatic {+csfle+} returns an error.

.. [#]

   While automatic {+csfle+} ({+csfle-abbrev+}) does not encrypt the
   `getMore` command, the response to the command may contain
   encrypted field values.
   
   - Applications configured with the correct {+csfle-abbrev+} options
     automatically decrypt those values.

   - Applications without the correct {+csfle-abbrev+} options only see
     the encrypted values.

.. _csfle-supported-query-operators:

## Supported Query Operators

Drivers configured for automatic {+csfle+} allow the following query
operators when issued against :ref:`deterministically encrypted
<csfle-deterministic-encryption>` fields:

- `$eq` 
- `$ne` 
- `$in` 
- `$nin`
- `$and`
- `$or`
- `$not`
- `$nor`

Queries that compare an encrypted field to ``null`` or a regular
expression always return an error even when using a supported query
operator. Queries issuing these operators against a :ref:`randomly
encrypted <csfle-random-encryption>` field return an error.

The `$exists` operator has normal behavior when issued against
both deterministically and randomly encrypted fields.

Queries specifying any other query operator against an encrypted field
return an error.

The following query operators return an error *even if* not issued
against an encrypted field:

- `$text`
- `$where`
- `$jsonSchema`

> **Note:** Unexpected Behavior with BinData

   MongoDB stores client-side field level encrypted fields as a
   :bsontype:`BinData <data_binary>` blob. Read and write operations
   issued against the encrypted ``BinData`` value may have unexpected or
   incorrect behavior as compared to issuing that same operation against
   the decrypted value. Certain operations have strict BSON type support
   where issuing them against a ``BinData`` value returns an error.

   - Drivers using automatic {+csfle+} parse read and write operations
     for operators or expressions that do not support ``BinData`` values
     *or* that have unexpected behavior when issued against ``BinData``
     values.

   - Applications using explicit (manual) {+csfle+} *may* use this page
     as guidance for issuing read and write operations against encrypted
     fields.

.. _csfle-supported-insert-operation:

## Unsupported Insert Operations

Drivers configured for automatic {+csfle+} do *not* support insert
commands with the following behavior: 

- Inserting a document with ``Timestamp(0,0)`` associated to an
  encrypted field. The ``(0,0)`` value indicates that the
  `~bin.mongod` should generate the Timestamp. When the
  `~bin.mongod` cannot generated encrypted fields, the resulting
  timestamp is unencrypted.

- Inserting a document without an encrypted ``_id`` *if* the configured
  automatic schema specifies an encrypted ``_id`` field. When the
  `~bin.mongod` automatically generates an unencrypted
  `ObjectId`, omitting ``_id`` from documents results in
  documents that do not conform to the automatic encryption rules.

- Inserting a document with an array associated to a
  `deterministically encrypted`
  field. Automatic {+csfle+} does not support deterministically
  encrypting arrays.

.. _csfle-supported-update-operators:

## Supported Update Operators

Drivers configured for automatic {+csfle+} allow the following update
operators when issued against :ref:`deterministically encrypted
<csfle-deterministic-encryption>` fields:

- `$set`
- `$unset`
- `$rename`

When you use the `$rename` operator on encrypted fields, the
automatic JSON schema must specify the same encryption metadata for the
source and target field names.

Updates specifying any other update operator against an encrypted field
return an error.

Update operations with the following behavior return an error
*even if* using a supported operator:

- The update operation produces an array inside of an encrypted path. 

- The update operation uses aggregation expression syntax.

For update operations specifying a :ref:`query filter
<update-command-q>` on deterministically encrypted fields, the query
filter must use only :ref:`supported operators
<csfle-supported-query-operators>` on those fields.

.. _csfle-supported-aggregation-stages:

## Supported Aggregation Stages

Drivers configured for automatic {+csfle+} support the following
aggregation pipeline stages:

- `$addFields`
- `$bucket`
- `$bucketAuto`
- `$collStats`
- `$count`
- `$geoNear`
- `$graphLookup` (For usage requirements, see 
  `csfle-lookup-graphLookup-behavior`)
- `$group` (For usage requirements, see
  `csfle-group-behavior`)
- `$indexStats`
- `$limit`
- `$lookup` (For usage requirements, see 
  `csfle-lookup-graphLookup-behavior`)
- `$match`
- `$project`
- `$redact`
- `$replaceRoot`
- `$sample`
- `$skip`
- `$sort`
- `$sortByCount`
- `$unwind`

Pipelines operating on collections configured for automatic encryption
that specify any other stage return an error.

.. |encryption| replace:: Client-Side Field Level Encryption

> **Note:** 

   The ``$rerank`` stage isn't supported with clients configured for
   automatic encryption using |encryption|. A pipeline that contains
   ``$rerank`` fails with an error such as ``Unrecognized pipeline
   stage name: '$rerank'``.

   The limitation applies to all collections, including collections
   that have no encrypted fields, and to the use of ``$rerank``
   inside sub-pipelines such as `$unionWith`.

For each supported pipeline stage, MongoDB tracks fields that
*must* be encrypted as they pass through the supported pipelines and
marks them for encryption.

Each supported stage must specify only supported
`query operators` and
:ref:`aggregation expressions
<csfle-supported-aggregation-expressions>`.

.. _csfle-group-behavior:

### ``$group`` Behavior

`$group` has the following behaviors specific to {+csfle+}:

`$group` supports:

- Grouping on deterministically encrypted fields.
- Using :group:`$addToSet` and :group:`$push` accumulators on
  encrypted fields.
  
$group does not support:

- Matching on the array returned by  :group:`$addToSet` and
  :group:`$push` accumulators.
- Arithmetic accumulators on encrypted fields.

.. _csfle-lookup-graphLookup-behavior:

### ``$lookup`` and ``$graphLookup`` Behavior

Starting in MongoDB 8.1, you can reference multiple encrypted collections in a 
`$lookup` stage. However, ``$lookup`` does not support: 

- Using an encrypted field as the join field in the ``localField`` or 
  ``foreignField`` unless you are performing a self-join operation. 

- Using any field in an encrypted array. An array is considered as encrypted if 
  it contains any encrypted elements. 

  - For example, you can't use any field within the resulting 
    `as` array of the ``$lookup`` 
    operation unless you `$unwind` the ``as`` field.

Automatic {+csfle+} supports the `$graphLookup` stage *only if* the 
``from`` collection matches the collection on which the aggregation runs against 
(specifically, self-lookup operations). `$graphLookup` stages that 
reference a different ``from`` collection return an error.

.. _csfle-supported-aggregation-expressions:

### Supported Aggregation Expressions

Drivers configured for automatic {+csfle+} allow aggregation stages
using the following expressions against :ref:`deterministically
encrypted <csfle-deterministic-encryption>` fields:

- `$cond`
- `$eq`
- `$ifNull`
- `$in`
- `$let`
- `$literal`
- `$ne`
- `$switch`

All other aggregation expressions return an error if issued against
encrypted fields.

Aggregation stages with the following behavior return an error
*even if* using a supported aggregation expression:

## Unsupported Field Types

Drivers configured for automatic {+csfle+} ({+csfle-abbrev+}) do *not* support any
read or write operation that requires encrypting the following value
types:

- :bsontype:`MaxKey`
- :bsontype:`MinKey`
- ``null``
- ``undefined``

Encryption does not adequately hide the type information for these
values.

{+csfle-abbrev+} does not support automatic encryption on fields within an 
array of documents.

Automatic {+csfle-abbrev+} *also* does not support read or write operations on a
deterministically encrypted field where the operation compares the
encrypted field to the following value types:

- ``array``
- ``bool``
- ``decimal128``
- ``double``
- ``object``
