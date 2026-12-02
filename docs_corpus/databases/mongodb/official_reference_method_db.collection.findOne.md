========================================

# db.collection.findOne() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/findOne/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/read/retrieve-data/#find-one-document
      :id: java-rs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/csharp/current/fundamentals/crud/read-operations/retrieve/#find-one-document
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_collection_find_with_opts.html
      :id: c

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/cpp/cpp-driver/upcoming/read/retrieve/#find-one-document
      :id: cpp

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/read/retrieve/#find-one-document
      :id: pymongo

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/node/current/usage-examples/findOne/
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/crud/read-operations/retrieve/#find-one-document
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/read/retrieve/#find-one-document
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/read/retrieve/#find-one-document
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/findOne/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-find-iterable/index.html#-1236442442%2FFunctions%2F305748649
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/current/reference/queries/
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/crud/read-operations/retrieve/#find-one-document
      :id: rust

## Definition

.. method:: db.collection.findOne(query, projection, options)

   .. |dbcommand| replace:: `find` command

   Returns one document that satisfies the specified query criteria on
   the collection or `view`. 
   
   The returned document may vary depending on the number of documents 
   that match the query criteria, and the 
   `query plan` used:

   .. list-table::
      :header-rows: 1
      :widths: 25, 25, 50

      * - Number of matching documents
        - Query plan
        - Result

      * - 0
        - Any
        - The method returns ``null``

      * - 1
        - Any
        - The method returns the document that satisfies the specified 
          query criteria.
      
      * - 2 or more
        - Collection Scan
        - The method returns the first document according to the 
          :term:`natural order`. In :term:`capped collections 
          <capped collection>`, natural order is the same as 
          insertion order.

      * - 2 or more
        - Index Scan
        - The method returns the first document retrieved from the 
          index.

   .. important:: 
   
      If the query plan changes to use a different index, the method 
      may return a different document. If your use case requires that 
      a particular record is chosen consistently, you must use the 
      ``options`` document to specify a sort. For details on using 
      ``findOne()`` with an ``options`` document, see the 
      `example`.

   If you specify a ``projection`` parameter, 
   `~db.collection.findOne()` returns a document that only 
   contains the ``projection`` fields. The ``_id`` field is always 
   included unless you explicitly exclude it.

   .. note:: 

      Although similar to the `~db.collection.find()` method,
      ``findOne()`` returns a document
      rather than a cursor.

## Compatibility

.. |operator-method| replace:: ``db.collection.findOne()``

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

``db.collection.findOne()`` has the following
form:

```javascript
db.collection.findOne( <query>, <projection>, <options> )
```

``db.collection.findOne()`` takes the following
parameters:

## Behavior

.. |operation| replace:: ``findOne()``

### Client Disconnection

.. _findOne-projection:

### Projection

> **Note:** Language Consistency

   As part of making `~db.collection.find` and
   `~db.collection.findAndModify` projection consistent with
   aggregation's `$project` stage:
   
   - The `~db.collection.find` and
     `~db.collection.findAndModify` projection can accept
     :ref:`aggregation expressions and syntax
     <aggregation-expressions>`.

   - MongoDB enforces additional restrictions with regards to
     projections. See :limit:`Projection Restrictions` for details.

The ``projection`` parameter determines which fields are returned in
the matching documents. The ``projection`` parameter takes a document
of the following form:

```javascript
{ field1: <value>, field2: <value> ... }
```

> **Note:** 

   .. include:: /includes/find-projection-arg-option-diff.rst

### Embedded Field Specification

### ``_id`` Field Projection

### Inclusion or Exclusion

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### With Empty Query Specification

The following operation returns a single document from
the ``movies`` collection in the ``sample_mflix`` database:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/empty-specification.snippet.empty-specification.js
   :language: javascript
   :category: usage example   

### With a Query Specification

The following operation returns the first matching document from the
``movies`` collection where either the ``title`` field starts with the
letter "T" **or** the ``year`` field is less than 1950:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/query-specification.snippet.query-specification.js
   :language: javascript
   :category: usage example

### With a Projection

The ``projection`` parameter specifies which fields to return. The
parameter contains either include or exclude specifications, not both,
unless the exclude is for the ``_id`` field.

### Specify the Fields to Return

The following operation finds a document in the ``movies`` collection and
returns only the ``title``, ``genres``, and ``imdb`` fields:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/specify-return-fields.snippet.specify-return-fields.js
   :language: javascript
   :category: usage example

### Return All but the Excluded Fields

The following operation returns a document in the ``movies`` collection
where the ``cast`` array contains ``"Al Pacino"``. The projection returns all
fields *except* the ``_id`` field, the ``votes`` field in the ``imdb``
embedded document, and the ``fullplot`` field:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/exclude-return-fields.snippet.exclude-return-fields.js
   :language: javascript
   :category: usage example

.. _findOne-with-options:

### With an Option

The following operation uses the ``sort`` option to return the first 
matching document from the *sorted* ``movies`` collection. In this
example, the collection is sorted by ``year`` in ascending order.

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/use-option.snippet.use-option.js
   :language: javascript
   :category: usage example

### The ``findOne`` Result Document

You cannot apply cursor methods to the result of
``findOne()`` because a single document is
returned. You have access to the document directly:

code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/result-document.snippet.result-document.js
   :language: javascript
   :category: usage example

### Use Variables in ``let`` Option

You can specify query options to modify query behavior and indicate how
results are returned.

For example, to define variables that you can access elsewhere in the
``findOne`` method, use the ``let`` option. To filter results using a
variable, you must access the variable within the `$expr`
operator.

The following example defines a ``targetTitle`` variable in ``let`` and
uses the variable to retrieve the movie titled ``"The Godfather"``:

```javascript
.. input::  /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/use-let.snippet.use-let.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/mongosh-commands/db.collection.findOne/use-let-output.sh
   :visible: false
   :language: javascript
```
