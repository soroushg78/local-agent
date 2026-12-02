==================================

# Mongo.bulkWrite() (mongosh method)

## Definition

.. method:: Mongo.bulkWrite(operations, options)

``Mongo.bulkWrite()`` performs multiple write operations across multiple databases
and collections in a single call, unlike `db.collection.bulkWrite()`
which operates on a single collection.

> **Note:** 

   Requires MongoDB 8.0 or later.

   To use ``bulkWrite()`` in a multi-document transaction, call
   `Session.bulkWrite()`. It accepts the same parameters
   as ``Mongo.bulkWrite()`` and associates the operation with the
   session.

## Syntax

You can call ``bulkWrite()`` on the current `Mongo` instance
by using the following syntax:

```javascript
db.getMongo().bulkWrite( 
  [
    { 
      namespace: "<db1.collection1>",
      name: "insertOne",
      document: { ... }
    },
    {
      namespace: "<db2.collection2>",
      name: "replaceOne",
      filter: { ... }
    }
  ],
  {
    ordered: boolean,
    verboseResults: boolean,
    bypassDocumentValidation: boolean,
    let: Document
  }
)
```

You can also call it on a different ``Mongo`` instance, like in the following
example:

```javascript
const otherMongo = Mongo("<other connection string>");

otherMongo.bulkWrite([{ namespace: "<db.collection>", ... }]);
```

``bulkWrite()`` accepts two parameters: 

A document in ``operations`` can represent one of six operations:

- insert one
- replace one
- update one
- update many
- delete one
- delete many

The following sections describe the syntax you must use for
documents that represent each operation.

### Insert One

```javascript
{
   namespace: '<db.collection>',
   name: 'insertOne',
   document: Document
}
```

> **Note:** 
   
   If the document does not include an ``_id`` field,
   ``mongosh`` automatically generates one.

     

### Update One and Update Many

``updateOne`` updates the first document matching the filter.
``updateMany`` updates all documents matching the filter.

```javascript
{
   namespace: '<db>.<collection>',
   name: 'updateOne' | 'updateMany',
   filter: Document,
   update: Document | Document[],
   arrayFilters?: Document[],
   hint?: Document | string,
   collation?: Document,
   upsert?: boolean
}
```

### Replace One

```javascript
{
   namespace: '<db>.<collection>',
   name: 'replaceOne',
   filter: Document,
   replacement: Document,
   hint?: Document | string,
   collation?: Document
}
```

### Delete One or Many

``deleteOne`` deletes the first document matching the filter.
``deleteMany`` deletes all documents matching the filter.

```javascript
{
   namespace: '<db>.<collection>',
   name: 'deleteOne' | 'deleteMany',
   filter: Document,
   hint?: Document | string,
   collation?: Document
}
```

.. _mongo-bulk-write-options:

### Options

```javascript
{
   ordered?: boolean,
   verboseResults?: boolean,
   bypassDocumentValidation?: boolean,
   let?: Document
}
```

## Output

``bulkWrite()`` returns an object with the following fields:

```javascript
{
   acknowledged: boolean,
   insertedCount: int,
   matchedCount: int,
   modifiedCount: int,
   deletedCount: int,
   upsertedCount: int,
   insertResults?: map(int, document),
   updateResults?: map(int, document),
   deleteResults?: map(int, document)
}
```

## Examples

This example uses `Mongo.bulkWrite()` to perform 
the following operations in order:

- inserts a document into the ``db.authors`` collection
- inserts a document into the ``db.books`` collection
- updates the previous document

```javascript
db.getMongo().bulkWrite(
   [
      {
         namespace: 'db.authors',
         name: 'insertOne',
         document: { name: 'Stephen King' }
      },
      {
         namespace: 'db.books',
         name: 'insertOne',
         document: { name: 'It' }
      },
      {
         namespace: 'db.books',
         name: 'updateOne',
         filter: { name: 'It' },
         update: { $set: { year: 1986 } }
      }
   ],
   {
      ordered: true,
      bypassDocumentValidation: true
   }
)
```

``mongosh`` performs the bulk write in order and returns the following
document:

```javascript
{
   acknowledged: true,
   insertedCount: 2,
   matchedCount: 1,
   modifiedCount: 1,
   deletedCount: 0,
   upsertedCount: 0,
   insertResults: { '1': { insertedId: ObjectId('67ed8ce8efd926c84cab7945') },
                    '2': { insertedId: ObjectId('67ed8ce8efd926c84cab7946') } }
   updateResults: { '1': { matchedCount: 1, modifiedCount: 1, didUpsert: false } }
}
```
