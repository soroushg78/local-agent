=====================================

# db.collection.find() (mongosh method)

.. instruqt:: /mongodb-docs/tracks/db-collection-find-v2?token=em_J9Ddg3fzU3sHnFZN
   :title: Finding Documents Lab
   :drawer: 

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/fundamentals/crud/read-operations/retrieve/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/read/retrieve-data/
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/read-operations/retrieve/
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_find_with_opts.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/read/retrieve/
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/read/retrieve/
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/fundamentals/crud/read-operations/retrieve/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/read-operations/retrieve/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/reference/method/MongoDBCollection-find/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/read-ops/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/upcoming/fundamentals/crud/read-operations/retrieve/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/kotlin/kotlin-sync-driver/current/read/retrieve/
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/queries/
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/read-operations/retrieve/
      :id: rust

## Definition

.. method:: db.collection.find(query, projection, options)

   .. |dbcommand| replace:: `find` command

   Selects documents in a collection or view and returns a
   `cursor` to the selected documents.

   :returns:

      A `cursor` to the documents that match the ``query``
      criteria. When ``find()``
      "returns documents," the method is actually returning a cursor to
      the documents.

## Compatibility

.. |command| replace:: method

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

``db.collection.find()`` has the following form:

```javascript
db.collection.find( <query>, <projection>, <options> )
```

### Parameters

``db.collection.find()`` takes the following
parameters:

## Behavior

.. _find-projection:

### Projection

The ``projection`` parameter determines which fields are returned in
the matching documents. The ``projection`` parameter takes a document
of the following form:

```javascript
{ <field1>: <value>, <field2>: <value> ... }
```

.. _find-options:

### Options

.. Note to author: This page duplicates the content from the github.io page:
.. https://mongodb.github.io/node-mongodb-native/6.5/interfaces/FindOptions.html
.. All the options defined here also work in mongosh

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

See `Projection Examples`.

### Sorting

When an operation both sorts *and* :term:`projects <projection>` with the same
fields, MongoDB sorts on the original field values before applying the
projection. For more information about operation order, see :ref:`find() Order
of Operations <find-order-of-operations>`. 

### Cursor Handling

Executing ``find()`` in `~bin.mongosh`
automatically iterates the cursor to display up to the first 20
documents. Type ``it`` to continue iteration.

To access the returned documents with a driver, use the appropriate
cursor handling mechanism for the :driver:`driver language
</>`.

### Read Concern

To specify the `read concern`, use
the `cursor.readConcern()` method.

### Sessions

For cursors created inside a session, you cannot call
`getMore` outside the session.

Similarly, for cursors created outside of a session, you cannot call
`getMore` inside a session.

### Session Idle Timeout

For operations that may be idle for longer than 30 minutes, associate
the operation with an explicit session using
`Mongo.startSession()` and periodically refresh the session
using the `refreshSessions` command. See :limit:`Session Idle
Timeout` for more information.

### Transactions

.. |operation| replace:: ``find()``

### Client Disconnection

### Query Settings

.. versionadded:: 8.0

You can use query settings to set index hints, set :ref:`operation
rejection filters <operation-rejection-filters>`, and other fields. The
settings apply to the `query shape` on the
entire cluster. The cluster retains the settings after shutdown.

The :term:`query optimizer` uses the query settings as an additional
input during query planning, which affects the plan selected to run the
query. You can also use query settings to block a query shape.

To add query settings and explore examples, see
`setQuerySettings`.

You can add query settings for `find`, `distinct`,
and `aggregate` commands.

Query settings have more functionality and are preferred over
deprecated `index filters`.

To remove query settings, use `removeQuerySettings`. To
obtain the query settings, use a `$querySettings` stage in an
aggregation pipeline.

## Examples

The examples in this section use documents from the :ref:`bios
collection <bios-example-collection>` where the documents
generally have the form:

```javascript
{
    "_id" : <value>,
    "name" : { "first" : <string>, "last" : <string> },       // embedded document
    "birth" : <ISODate>,
    "death" : <ISODate>,
    "contribs" : [ <string>, ... ],                           // Array of Strings
    "awards" : [
        { "award" : <string>, year: <number>, by: <string> }  // Array of embedded documents
        ...
    ]
}
```

To create and populate the ``bios`` collection, see
`bios collection`.

### Find All Documents in a Collection

The ``find()`` method with no parameters returns all documents from a
collection and all fields. The following example returns all documents
in the `bios collection`:

```javascript
db.bios.find()
```

### Sort returned documents

The following operation sorts the documents returned from the 
bios collection by the ``name`` field in ascending order:

```javascript
db.bios.find({}, { sort: { name: 1 }})
```

### Limit returned documents

The following operation limits the number of returned 
documents from the bios collection to 5:

```javascript
db.bios.find({}, { limit: 5 })
```

### Set starting point of returned documents

The following operation skips the first 5 documents and 
returns all remaining documents from the bios collection:

```javascript
db.bios.find({}, { skip: 5 })
```

### Find Documents that Match Query Criteria

### Query for Equality

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where ``_id`` equals
  ``5``:

  .. code-block:: javascript

     db.bios.find( { _id: 5 } )

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where the field
  ``last`` in the ``name`` embedded document equals ``"Hopper"``:

  .. code-block:: javascript

     db.bios.find( { "name.last": "Hopper" } )

  .. note::

     To access fields in an embedded document, use :ref:`dot notation
     <document-dot-notation-embedded-fields>` (``"<embedded
     document>.<field>"``).

### Query Using Operators

To find documents that match a set of selection criteria, call
``find()`` with the ``<criteria>`` parameter.

MongoDB provides various `query operators` to
specify the criteria.

- The following operation uses the `$in` operator to return
  documents in the :doc:`bios collection
  </reference/bios-example-collection>` where ``_id`` equals either
  ``5`` or ``ObjectId("507c35dd8fada716c89d0013")``:

  .. code-block:: javascript

     db.bios.find(
        { _id: { $in: [ 5, ObjectId("507c35dd8fada716c89d0013") ] } }
     )

- The following operation uses the `$gt` operator returns all
  the documents from the ``bios`` collection where ``birth`` is
  greater than ``new Date('1950-01-01')``:

  .. code-block:: javascript

     db.bios.find( { birth: { $gt: new Date('1950-01-01') } } )

- The following operation uses the `$regex` operator to return
  documents in the :doc:`bios collection
  </reference/bios-example-collection>` where ``name.last`` field
  starts with the letter ``N`` (or is ``"LIKE N%"``)

  .. code-block:: javascript

     db.bios.find(
        { "name.last": { $regex: /^N/ } }
     )

For a list of the query operators, see `query-selectors`.

### Query for Ranges

Combine comparison operators to specify ranges for a field. The
following operation returns from the :doc:`bios collection
</reference/bios-example-collection>` documents where ``birth`` is
between ``new Date('1940-01-01')`` and ``new Date('1960-01-01')``
(exclusive):

```javascript
db.bios.find( { birth: { $gt: new Date('1940-01-01'), $lt: new Date('1960-01-01') } } )
```

### Query for Multiple Conditions

The following operation returns all the documents from the :doc:`bios
collection </reference/bios-example-collection>` where ``birth`` field
is `greater than` ``new Date('1950-01-01')`` and ``death``
field does not exists:

```javascript
db.bios.find( {
   birth: { $gt: new Date('1920-01-01') },
   death: { $exists: false }
} )
```

### Compare Two Fields from A Single Document

``$expr`` can contain expressions that compare fields from the same
document.

The following operation uses `$expr` to find documents in the
``movies`` collection where the Rotten Tomatoes viewer rating exceeds
the critic rating:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/expr/find.snippet.expr-find-viewer-gt-critic.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/expr/find-output.js
   :language: javascript
```

.. _query-subdocuments:
.. _query-embedded-documents:

### Query Embedded Documents

The following examples query the ``name`` embedded field in the
`bios collection`.

### Query Exact Matches on Embedded Documents

The following operation returns documents in the :doc:`bios collection
</reference/bios-example-collection>` where the embedded document ``name`` is
*exactly* ``{ first: "Yukihiro", last: "Matsumoto" }``, including the
order:

```javascript
db.bios.find(
    { name: { first: "Yukihiro", last: "Matsumoto" } }
)
```

The ``name`` field must match the embedded document exactly. The query does
**not** match documents with the following ``name`` fields:

```javascript
{
   first: "Yukihiro",
   aka: "Matz",
   last: "Matsumoto"
}

{
   last: "Matsumoto",
   first: "Yukihiro"
}
```

### Query Fields of an Embedded Document

The following operation returns documents in the :doc:`bios collection
</reference/bios-example-collection>` where the embedded document ``name``
contains a field ``first`` with the value ``"Yukihiro"`` and a field
``last`` with the value ``"Matsumoto"``. The query uses :term:`dot
notation` to access fields in an embedded document:

```javascript
db.bios.find(
   {
     "name.first": "Yukihiro",
     "name.last": "Matsumoto"
   }
)
```

The query matches the document where the ``name`` field contains an
embedded document with the field ``first`` with the value ``"Yukihiro"`` and a
field ``last`` with the value ``"Matsumoto"``. For instance, the query
would match documents with ``name`` fields that held either of the
following values:

```javascript
{
  first: "Yukihiro",
  aka: "Matz",
  last: "Matsumoto"
}

{
  last: "Matsumoto",
  first: "Yukihiro"
}
```

### Query Arrays

### Query for an Array Element

The following examples query the ``contribs`` array in the :doc:`bios
collection </reference/bios-example-collection>`.

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where the array
  field ``contribs`` contains the element ``"UNIX"``:

  .. code-block:: javascript

     db.bios.find( { contribs: "UNIX" } )

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where the array
  field ``contribs`` contains the element ``"ALGOL"`` or ``"Lisp"``:

  .. code-block:: javascript

     db.bios.find( { contribs: { $in: [ "ALGOL", "Lisp" ]} } )

- The following operation use the `$all` query operator to
  return documents in the :doc:`bios collection
  </reference/bios-example-collection>` where the array field
  ``contribs`` contains both the elements ``"ALGOL"`` and ``"Lisp"``:

  .. code-block:: javascript

     db.bios.find( { contribs: { $all: [ "ALGOL", "Lisp" ] } } )

  For more examples, see `$all`.  See also `$elemMatch`.

- The following operation uses the `$size` operator to return
  documents in the :doc:`bios collection
  </reference/bios-example-collection>` where the array size
  of ``contribs`` is 4:

  .. code-block:: javascript

     db.bios.find( { contribs: { $size: 4 } } )

### Query an Array of Documents

The following examples query the ``awards`` array in the :doc:`bios
collection </reference/bios-example-collection>`.

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where the ``awards``
  array contains an element with ``award`` field equals
  ``"Turing Award"``:

  .. code-block:: javascript

     db.bios.find(
        { "awards.award": "Turing Award" }
     )

- The following operation returns documents in the :doc:`bios
  collection </reference/bios-example-collection>` where the ``awards``
  array contains at least one element with both the ``award`` field
  equals ``"Turing Award"`` and the ``year`` field greater than 1980:

  .. code-block:: javascript

     db.bios.find(
        { awards: { $elemMatch: { award: "Turing Award", year: { $gt: 1980 } } } }
     )

  Use the `$elemMatch` operator to specify multiple criteria on
  an array element.

For more information and examples of querying an array, see:

- `/tutorial/query-arrays`

- `/tutorial/query-array-of-documents`

For a list of array specific query operators, see `operator-query-array`.

### Query for BSON Regular Expressions

To find documents that contain BSON regular expressions as values, call
``find()`` with the ``bsonRegExp`` option set to
``true``. The ``bsonRegExp`` option allows you to return regular
expressions that can't be represented as JavaScript regular expressions.

The following operation returns documents in a collection named
``testbson`` where the value of a field named ``foo`` is a
``BSONRegExp`` type:  

```javascript
.. input:: 
   :language: javascript

   db.testbson.find( {}, {}, { bsonRegExp: true } )

.. output:: 
   :language: javascript

   [
     {
       _id: ObjectId('65e8ba8a4b3c33a76e6cacca'),
       foo: BSONRegExp('(?-i)AA_', 'i')
     }
   ]
```

.. _find-projection-examples:

### Projections

The `projection` parameter specifies which fields
to return. The parameter contains either include or exclude
specifications, not both, unless the exclude is for the ``_id`` field.

> **Note:** 

   Unless the ``_id`` field is explicitly excluded in the projection
   document ``_id: 0``, the ``_id`` field is returned.

### Specify the Fields to Return

The following operation finds all documents in the :doc:`bios collection
</reference/bios-example-collection>` and returns only the ``name``
field, ``contribs`` field and ``_id`` field:

```javascript
db.bios.find( { }, { name: 1, contribs: 1 } )
```

### Explicitly Excluded Fields

The following operation queries the :doc:`bios collection
</reference/bios-example-collection>` and returns all fields *except*
the ``first`` field in the ``name`` embedded document and the ``birth``
field:

```javascript
db.bios.find(
   { contribs: 'OOP' },
   { 'name.first': 0, birth: 0 }
)
```

### Explicitly Exclude the ``_id`` Field

> **Note:** 

   Unless the ``_id`` field is explicitly excluded in the projection
   document ``_id: 0``, the ``_id`` field is returned.

The following operation finds documents in the :doc:`bios collection
</reference/bios-example-collection>` and returns only the ``name``
field and the ``contribs`` field:

```javascript
db.bios.find(
   { },
   { name: 1, contribs: 1, _id: 0 }
)
```

### On Arrays and Embedded Documents

The following operation queries the :doc:`bios collection
</reference/bios-example-collection>` and returns the ``last`` field in
the ``name`` embedded document and the first two elements in the ``contribs``
array:

```javascript
db.bios.find(
   { },
   { _id: 0, 'name.last': 1, contribs: { $slice: 2 } } )
```

You can also specify embedded fields using the nested form. For example:

```javascript
db.bios.find(
   { },
   { _id: 0, name: { last: 1 }, contribs: { $slice: 2 } }
)
```

### Use Aggregation Expression

The ``find()`` projection can accept
`aggregation expressions and syntax`.

With the use of aggregation expressions and syntax, you can project new
fields or project existing fields with new values. For example, the
following operation uses aggregation expressions to override the value
of the ``name`` and ``awards`` fields as well as to include new fields
``reportDate``, ``reportBy``, and ``reportNumber``.

```javascript
db.bios.find(
   { },
   {
     _id: 0,
     name: { 
        $concat: [ 
           { $ifNull: [ "$name.aka", "$name.first" ] },
           " ",
           "$name.last"
        ]
     },
     birth: 1,
     contribs: 1,
     awards: { $cond: { if: { $isArray: "$awards" }, then: { $size: "$awards" }, else: 0 } },
     reportDate: { $dateToString: {  date: new Date(), format: "%Y-%m-%d" } },
     reportBy: "hellouser123",
     reportNumber: { $literal: 1 }
   }
)
```

To set the ``reportRun`` field to the value ``1`` 
The operation returns the following documents:

```javascript
{ "birth" : ISODate("1924-12-03T05:00:00Z"), "contribs" : [ "Fortran", "ALGOL", "Backus-Naur Form", "FP" ], "name" : "John Backus", "awards" : 4, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1927-09-04T04:00:00Z"), "contribs" : [ "Lisp", "Artificial Intelligence", "ALGOL" ], "name" : "John McCarthy", "awards" : 3, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1906-12-09T05:00:00Z"), "contribs" : [ "UNIVAC", "compiler", "FLOW-MATIC", "COBOL" ], "name" : "Grace Hopper", "awards" : 4, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1926-08-27T04:00:00Z"), "contribs" : [ "OOP", "Simula" ], "name" : "Kristen Nygaard", "awards" : 3, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1931-10-12T04:00:00Z"), "contribs" : [ "OOP", "Simula" ], "name" : "Ole-Johan Dahl", "awards" : 3, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1956-01-31T05:00:00Z"), "contribs" : [ "Python" ], "name" : "Guido van Rossum", "awards" : 2, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1941-09-09T04:00:00Z"), "contribs" : [ "UNIX", "C" ], "name" : "Dennis Ritchie", "awards" : 3, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1965-04-14T04:00:00Z"), "contribs" : [ "Ruby" ], "name" : "Matz Matsumoto", "awards" : 1, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "birth" : ISODate("1955-05-19T04:00:00Z"), "contribs" : [ "Java" ], "name" : "James Gosling", "awards" : 2, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
{ "contribs" : [ "Scala" ], "name" : "Martin Odersky", "awards" : 0, "reportDate" : "2020-06-05", "reportBy" : "hellouser123", "reportNumber" : 1 }
```

.. _crud-read-cursor:

### Iterate the Returned Cursor

The ``find()`` method returns a
`cursor` to the results.

In `~bin.mongosh`, if the returned cursor is not assigned to a
variable using the ``var`` keyword, the cursor is automatically iterated to
access up to the first 20 documents that match the query. You can update the
``displayBatchSize`` variable to change the number of automatically
iterated documents.

The following example sets the batch size to 3. Future ``find()``
operations will only return 3 documents per cursor iteration.

```javascript
config.set( "displayBatchSize", 3 )
```

To manually iterate over the results, assign the returned cursor to a variable
with the ``var`` keyword, as shown in the following sections.

### With Variable Name

The following example uses the variable ``myCursor`` to iterate over the
cursor and print the matching documents:

```javascript
var myCursor = db.bios.find( );

myCursor
```

### With ``next()`` Method

The following example uses the cursor method `~cursor.next()` to
access the documents:

```javascript
var myCursor = db.bios.find( );

var myDocument = myCursor.hasNext() ? myCursor.next() : null;

if (myDocument) {
    var myName = myDocument.name;
    print (tojson(myName));
}
```

To print, you can also use the ``printjson()`` method instead of
``print(tojson())``:

```javascript
if (myDocument) {
   var myName = myDocument.name;
   printjson(myName);
}
```

### With ``forEach()`` Method

The following example uses the cursor method `~cursor.forEach()`
to iterate the cursor and access the documents:

```javascript
var myCursor = db.bios.find( );

myCursor.forEach(printjson);
```

.. _find-modify-cursor:

### Modify the Cursor Behavior

`~bin.mongosh` and the :driver:`drivers
</>` provide several cursor methods that call on the
*cursor* returned by ``find()`` to
modify its behavior.

### Order Documents in the Result Set

The `~cursor.sort()` method orders the documents in the result
set. The following operation returns documents in the :doc:`bios
collection </reference/bios-example-collection>` sorted in ascending
order by the ``name`` field:

```javascript
db.bios.find().sort( { name: 1 } )
```

`~cursor.sort()` corresponds to the ``ORDER BY``
statement in SQL.

### Limit the Number of Documents to Return

The `~cursor.limit()` method limits the number of documents in
the result set. The following operation returns at most ``5`` documents
in the `bios collection`:

```javascript
db.bios.find().limit( 5 )
```

`~cursor.limit()` corresponds to the ``LIMIT``
statement in SQL.

### Set the Starting Point of the Result Set

The `~cursor.skip()` method controls the starting point of the
results set. The following operation skips the first ``5`` documents in
the `bios collection` and
returns all remaining documents:

```javascript
db.bios.find().skip( 5 )
```

### Specify Collation

The `~cursor.collation()` method specifies the :ref:`collation
<collation>` for the ``find()`` operation.

```javascript
db.bios.find( { "name.last": "hopper" } ).collation( { locale: "en_US", strength: 1 } )
```

### Combine Cursor Methods

The following statements chain cursor methods `~cursor.limit()`
and `~cursor.sort()`:

```javascript
db.bios.find().sort( { name: 1 } ).limit( 5 )
db.bios.find().limit( 5 ).sort( { name: 1 } )
```

The two statements are equivalent; i.e. the order in which you chain
the `~cursor.limit()` and the `~cursor.sort()` methods
is not significant. Both statements return the first five documents, as
determined by the ascending sort order on 'name'.

.. _find-cursor-methods:

### Available ``mongosh`` Cursor Methods

.. hlist::
   :columns: 2

   - `cursor.allowDiskUse()`
   - `cursor.batchSize()`
   - `cursor.close()`
   - `cursor.isClosed()`
   - `cursor.collation()`
   - `cursor.comment()`
   - `cursor.count()`
   - `cursor.explain()`
   - `cursor.forEach()`
   - `cursor.hasNext()`
   - `cursor.hint()`
   - `cursor.isExhausted()`
   - `cursor.itcount()`
   - `cursor.limit()`
   - `cursor.map()`
   - `cursor.max()`
   - `cursor.maxTimeMS()`
   - `cursor.min()`
   - `cursor.next()`
   - `cursor.noCursorTimeout()`
   - `cursor.objsLeftInBatch()`
   - `cursor.pretty()`
   - `cursor.readConcern()`
   - `cursor.readPref()`
   - `cursor.returnKey()`
   - `cursor.showRecordId()`
   - `cursor.size()`
   - `cursor.skip()`
   - `cursor.sort()`
   - `cursor.tailable()`
   - `cursor.toArray()`

### Use Variables in ``let`` Option

You can specify query options to modify query behavior and indicate how
results are returned.

For example, to define variables that you can access elsewhere in the
``find`` method, use the ``let`` option. To filter results using a
variable, you must access the variable within the `$expr`
operator.

Create a collection ``cakeFlavors``:

```javascript
db.cakeFlavors.insertMany( [
   { _id: 1, flavor: "chocolate" },
   { _id: 2, flavor: "strawberry" },
   { _id: 3, flavor: "cherry" }
] )
```

The following example defines a ``targetFlavor`` variable in ``let`` and
uses the variable to retrieve the chocolate cake flavor:

```javascript
db.cakeFlavors.find(
   { $expr: { $eq: [ "$flavor", "$$targetFlavor" ] } },
   { _id: 0 },
   { let : { targetFlavor: "chocolate" }
} )
```

Output:

```javascript
[ { flavor: 'chocolate' } ]
```

.. _find-user-roles-system-variable-example:

### Retrieve Documents for Roles Granted to the Current User

Starting in MongoDB 7.0, you can use the new :variable:`USER_ROLES`
system variable to return user `roles`.

The scenario in this section shows users with various roles who have
limited access to documents in a collection containing budget
information.

The scenario shows one possible use of ``USER_ROLES``. The ``budget``
collection contains documents with a field named ``allowedRoles``. As
you'll see in the following scenario, you can write queries that compare
the user roles found in the ``allowedRoles`` field with the roles
returned by the ``USER_ROLES`` system variable.

> **Note:** 

   For another ``USER_ROLES`` example scenario, see
   `create-view-user-roles-system-variable-medical-example`. That
   example doesn't store the user roles in the document fields, as is
   done in the following example.

For the budget scenario in this section, perform the following steps to
create the roles, users, and ``budget`` collection:

.. procedure::
   :style: normal

   .. step:: Create the roles

      Run:

      .. code-block:: javascript

         db.createRole( { role: "Marketing", roles: [], privileges: [] } )
         db.createRole( { role: "Sales", roles: [], privileges: [] } )
         db.createRole( { role: "Development", roles: [], privileges: [] } )
         db.createRole( { role: "Operations", roles: [], privileges: [] } )

   .. step:: Create the users

      Create users named ``John`` and ``Jane`` with the required roles.
      Replace the ``test`` database with your database name.

      .. code-block:: javascript

         db.createUser( {
            user: "John",
            pwd: "jn008",
            roles: [
               { role: "Marketing", db: "test" },
               { role: "Development", db: "test" },
               { role: "Operations", db: "test" },
               { role: "read", db: "test" }
            ]
         } )

         db.createUser( {
            user: "Jane",
            pwd: "je009",
            roles: [
               { role: "Sales", db: "test" },
               { role: "Operations", db: "test" },
               { role: "read", db: "test" }
            ]
         } )

   .. step:: Create the collection

      Run:

      .. code-block:: javascript

         db.budget.insertMany( [
            {
               _id: 0,
               allowedRoles: [ "Marketing" ],
               comment: "For marketing team",
               yearlyBudget: 15000
            }, 
            {
               _id: 1,
               allowedRoles: [ "Sales" ],
               comment: "For sales team",
               yearlyBudget: 17000,
               salesEventsBudget: 1000
            },
            {
               _id: 2,
               allowedRoles: [ "Operations" ],
               comment: "For operations team",
               yearlyBudget: 19000,
               cloudBudget: 12000
            },
            {
               _id: 3,
               allowedRoles: [ "Development" ],
               comment: "For development team",
               yearlyBudget: 27000
            }
         ] )

Perform the following steps to retrieve the documents accessible to
``John``:

.. procedure::
   :style: normal

   .. step:: Log in as John

      .. include:: /includes/user-roles-system-variable-example-login-john.rst

   .. step:: Retrieve the documents

      .. include:: /includes/user-roles-system-variable-example-description-start.rst

      .. include:: /includes/user-roles-system-variable-example-find.rst

      .. include:: /includes/user-roles-system-variable-example-description.rst

   .. step:: Examine the documents

      .. include:: /includes/user-roles-system-variable-example-output-john.rst

Perform the following steps to retrieve the documents accessible to
``Jane``:

.. procedure::
   :style: normal

   .. step:: Log in as Jane

      .. include:: /includes/user-roles-system-variable-example-login-jane.rst

   .. step:: Retrieve the documents

      .. include:: /includes/user-roles-system-variable-example-find.rst

   .. step:: Examine the documents

      .. include:: /includes/user-roles-system-variable-example-output-jane.rst

### Modify a Query with options

The following examples show how you can use the ``options`` field
in a ``find()`` query. Use the following 
``insertMany()`` to setup the ``users`` collection:

```javascript
db.users.insertMany( [
   { username: "david", age: 27 },
   { username: "amanda", age: 25 },
   { username: "rajiv", age: 32 },
   { username: "rajiv", age: 90 }
] )
```

### limit with options

The following query limits the number of documents in the result set 
with the ``limit`` options parameter:

```javascript
db.users.find(
   { username : "rajiv"}, // query
   { age : 1 }, // projection
   { limit : 1 } // options
)
```

### allowDiskUse with options

The following query uses the ``options`` parameter to enable 
``allowDiskUse``:

```javascript
db.users.find(
   { username : "david" },
   { age : 1 },
   { allowDiskUse : true }
)
```

### explain with options

The following query uses the ``options`` parameter to get the 
``executionStats`` explain output:

```javascript
var cursor = db.users.find(
   { username: "amanda" },
   { age : 1 },
   { explain : "executionStats" }
)
cursor.next()
```

### Specify Multiple options in a query

The following query uses multiple ``options`` in a single query. This 
query uses ``limit`` set to ``2`` to return only two documents, and
``showRecordId`` set to ``true`` to return the position of the document
in the result set:

```javascript
db.users.find(
   {},
   { username: 1, age: 1 },
   {
     limit: 2, 
     showRecordId: true
   }
)
```

## Learn More

- `~db.collection.findOne()`
- `~db.collection.findAndModify()`
- `~db.collection.findOneAndDelete()`
- `~db.collection.findOneAndReplace()`
