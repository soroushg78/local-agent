.. _qe-reference-automatic-encryption-supported-operations:

# Supported Operations for {+qe+}

This page documents the specific data types, commands, query operators, update
operators, aggregation stages, and aggregation expressions supported for
{+qe+} compatible drivers. It outlines the behavior for operations using
automatic encryption, and operations using {+manual-enc+}.

> **Note:** Enterprise Feature

   Automatic encryption is available in MongoDB Enterprise and MongoDB Atlas

## Operations Using ``BinData``

MongoDB stores {+qe+} encrypted fields as a :bsontype:`BinData <data_binary>`
blob. Read and write operations issued against the encrypted ``BinData`` value
may have unexpected or incorrect behavior as compared to issuing that same
operation against the decrypted value. Certain operations have strict BSON type
support where issuing them against a ``BinData`` value returns an error. 

Official drivers compatible with {+qe+} parse read and write
operations for operators or expressions that don't support ``BinData`` values.

.. _qe-commands-supported-bson-types:

## BSON Types

The BSON types you can encrypt for a field depend on the field's
`query type`.

{+qe+} supports `configuring`
``queryType: "equality"`` for all `BSON types`
**except** the following:

- ``array``
- ``decimal``: Decimal (IEEE 754 Decimal128)
- ``double``: Double (IEEE 754 Binary64)
- ``object``

{+qe+} supports `configuring`
``queryType: "range"`` for the following :ref:`BSON types
<bson-types>`:

- ``date``: UTC DateTime (Int64)
- ``decimal``: Decimal (IEEE 754 Decimal128)
- ``double``: Double (IEEE 754 Binary64)
- ``int``: 32-bit integer
- ``long``: 64-bit integer

> **Note:** 

   The query type is the :ref:`configuration
   <qe-create-encryption-schema>` of the encrypted index, not the set
   of query operators by itself. In particular, ``decimal`` and
   ``double`` support ``queryType: "range"``, and MongoDB evaluates
   equality queries on these fields using the range index.

{+qe+} supports `configuring`
``queryType: "prefix"``, ``queryType: "suffix"``, and
``queryType: "substring"`` for the ``string`` BSON type only.

If you set ``queryType: "none"``, MongoDB encrypts the field but
does not make it queryable. {+qe+} supports ``queryType: "none"`` for
all `BSON types` **except** the
`unsupported BSON types` listed below,
including ``array`` and ``object``.

.. _qe-unsupported-bson-types:

### Unsupported BSON Types

Regardless of query type, {+qe+} does not support encrypting the
following BSON types because it doesn't adequately hide the type
information for these values:

- :bsontype:`MaxKey`
- :bsontype:`MinKey`
- ``null``
- ``undefined``

{+qe+} supports automatic and explicit encryption of ``array`` fields
if the query type is ``none``. You can encrypt an array, but not the
fields within it, and you can't query an encrypted array.

{+qe+} does not support read or write operations on an encrypted field
where the operation compares the encrypted field to the following value
types:

- ``array``
- ``object``

## CRUD

- {+qe+} doesn't support multi-document update or delete operations.
  `db.collection.updateMany()` and `db.collection.bulkWrite()` with more than one update or delete operation aren't supported.

- {+qe+} bulk write operations can target only one namespace. If a
  `bulkWrite` command specifies more than one namespace in
  ``nsInfo``, the operation returns an error.

- {+qe+} limits `db.collection.findAndModify()` arguments.

  - ``fields`` is not allowed
  - ``new`` must be false

- When performing an upsert operation, any encrypted fields in the
  filter are excluded from the insert.

.. _qe-commands-supported-automatic-encryption:

## Supported Read and Write Commands

{+qe+} compatible drivers support automatic encryption with the
following commands:

- `aggregate`
- `bulkWrite`
- `count`
- `delete`
- `explain`
- `find`
- `findAndModify`
- `insert`
- `update`

For any supported command, the drivers return an error if
the command uses an unsupported operator, aggregation stage, or aggregation
expression. For a complete list of the supported operators, stages, and
expressions, see the following sections:

- `Supported Query Operators`
- `Supported Update Operators`
- `Supported Aggregation Stages`
- `Supported Aggregation Expressions`

The following commands do not require automatic encryption. Official drivers
configured for automatic encryption pass these commands directly to the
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

Issuing any other command through a compatible driver configured for automatic
encryption returns an error.

.. [#]

   While automatic encryption does not encrypt the getMore command, the response
   to the command may contain encrypted field values.

   - Applications configured with the correct {+qe+} options automatically decrypt
     those values.

   - Applications without the correct encryption options see the encrypted values.

.. _qe-supported-query-operators:

## Supported Query Types & Operators

Drivers configured for automatic encryption support a limited set of query
operators when issued against an encrypted queryable field.

Querying non-encrypted fields or encrypted fields with a supported query
type returns encrypted data that is then decrypted at the client.

{+qe+} currently supports the following query types: 

- ``none``
- ``equality``
- ``range``
- ``prefix``
- ``suffix``
- ``substring``

If the query type is unspecified, it defaults to ``none``. If the query type is
``none``, MongoDB encrypts the field, and clients can't query it.

> **Note:** Comparison Support

   Comparison of an encrypted field to a plaintext value is supported.

   .. code-block:: json

      {$expr: {$eq: ["$encrypted1", "plaintext_value"]}}

   Comparison of one encrypted field to another encrypted field will fail.

   .. code-block:: json

      {$expr: {$eq: ["$encrypted1", "$encrypted2"]}}

Fields configured for ``queryType: "equality"`` support the following expressions:

- `$eq`
- `$ne`
- `$in`
- `$nin`
- `$and`
- `$or`
- `$not`
- `$nor`
- `$expr`
- `$exists`

Range queries implicitly convert equality queries to `$lte` and
`$gte`. Thus, fields configured for ``queryType: "range"`` support all 
expressions above, as well as the following expressions:

- `$lt`
- `$lte`
- `$gt`
- `$gte`

Queries specifying any other query operator against an
encrypted field return an error.  

.. _qe-query-unsupported:

### Unsupported Queries

Queries that compare an encrypted field to ``null`` or a regular expression
always throw an error, even if using a supported query operator.

When using a MongoClient configured for {+qe+}, the following query
operators throw an error, even if issued against an unencrypted field:

- `$text`
- `$where`
- `$jsonSchema`

.. _qe-supported-update-operators:

## Supported Update Operators

Drivers configured for automatic encryption support the following update operators
when issued against encrypted fields:

- `$set`
- `$unset`

Updates specifying any other update operator against an encrypted field
return an error.

Update operations with the following behavior throw an error, even if
using a supported operator:

- The update operation produces an array inside of an encrypted path.
- The update operation uses aggregation expression syntax.

For update operations specifying a `query filter`
on encrypted fields, the query filter must use only :ref:`supported operators
<csfle-supported-query-operators>` on those fields.

## Replacement-style Updates

Replacement-style updates are supported, however, if the replacement document
contains a ``Timestamp(0,0)`` inside a top-level encrypted field,
{+qe+} will error. The ``(0,0)`` value indicates that the
`~bin.mongod` should generate the Timestamp.  `~bin.mongod`
cannot generate encrypted fields.

.. _qe-supported-insert-operation:

## Unsupported Insert Operations

Compatible drivers configured for automatic encryption do not support insert
commands with the following behavior:

- Inserting a document with ``Timestamp(0,0)`` associated to an encrypted field.
  The ``(0,0)`` value indicates that the `~bin.mongod` should
  generate the Timestamp. Since the `~bin.mongod` cannot generate
  encrypted fields, the resulting timestamp would be unencrypted.

.. _qe-unsupported-aggregation-stages:

## Unsupported Aggregation Stages

Automatic encryption will not support aggregation stages that read from or
write to additional collections. These stages are:

- `$out`
- `$merge`

.. _qe-supported-aggregation-stages:

## Supported Aggregation Stages

Compatible drivers configured for automatic encryption support the following
aggregation pipeline stages:

- `$addFields`
- `$bucket`
- `$bucketAuto`
- `$collStats`
- `$count`
- `$geoNear`
- `$graphLookup` (For usage requirements, see 
  `qe-lookup-graphLookup-behavior`)
- `$group` on unencrypted fields
- `$indexStats`
- `$limit`
- `$lookup` (For usage requirements, see 
  `qe-lookup-graphLookup-behavior`)
- `$match`
- `$project`
- `$redact`
- `$replaceRoot`
- `$sample`
- `$skip`
- `$sort`
- `$sortByCount`
- `$unwind`

Aggregation pipelines operating on collections configured for automatic
encryption that specify any other stage return an error.

.. |encryption| replace:: Queryable Encryption

> **Note:** 

   The ``$rerank`` stage isn't supported with clients configured for
   automatic encryption using |encryption|. A pipeline that contains
   ``$rerank`` fails with an error such as ``Unrecognized pipeline
   stage name: '$rerank'``.

   The limitation applies to all collections, including collections
   that have no encrypted fields, and to the use of ``$rerank``
   inside sub-pipelines such as `$unionWith`.

For each supported pipeline stage, MongoDB tracks fields that *must* be
encrypted as they pass through the supported pipelines and marks them
for encryption.

Each supported stage must specify only supported
`query operators` and
:ref:`aggregation expressions
<qe-supported-aggregation-expressions>`.

.. _qe-lookup-graphLookup-behavior:

### ``$lookup`` and ``$graphLookup`` Behavior

Starting in MongoDB 8.1, you can reference multiple encrypted collections in a 
`$lookup` stage. However, ``$lookup`` does not support: 

- Using an encrypted field as the join field in the ``localField`` or 
  ``foreignField``. 

- Using any field in an encrypted array. An array is considered as encrypted if 
  it contains any encrypted elements. 

  - For example, you can't use any field within the resulting 
    `as` array of the ``$lookup`` 
    operation.

Automatic encryption supports `$graphLookup` *only if* the ``from`` 
collection matches the collection the aggregation runs against. ``$graphLookup`` 
stages that reference a different ``from`` collection return an error.

Automatic encryption does not support "connectionless" aggregation metadata
sources, which read metadata that doesn't pertain to a particular
collection, such as:

- `$currentOp`
- `changeStreams` for watching a database or the whole cluster
- `$listSessions`
- `$listLocalSessions`

Automatic encryption does not support the `$planCacheStats` stage
as the result may contain sensitive information.

.. _qe-supported-aggregation-expressions:

## Supported Aggregation Expressions

Compatible drivers configured for automatic encryption support the following
expressions against encrypted fields configured for equality queries:

- `$cond`
- `$eq`
- `$ifNull`
- `$in`
- `$let`
- `$literal`
- `$ne`
- `$switch`

Compatible drivers configured for automatic encryption support the following
expressions against encrypted fields configured for ``prefix``, ``suffix``, or
``substring`` queries:

- `$encStrStartsWith`
- `$encStrEndsWith`
- `$encStrContains`
- `$encStrNormalizedEq`

All other aggregation expressions return an error if issued against
encrypted fields.

Aggregation stages with the following behavior return an error,
even if using a supported aggregation expression:
