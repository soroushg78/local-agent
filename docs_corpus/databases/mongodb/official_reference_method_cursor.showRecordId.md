======================================

# cursor.showRecordId() (mongosh method)

## Definition

.. method:: cursor.showRecordId()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Appends the ``$recordId`` field to documents returned by a query.
   ``$recordId`` is the internal key that uniquely identifies a document
   in a collection. ``$recordId`` format:

   .. code-block:: javascript
      :copyable: false

      '$recordId': Long(<int>)

   :returns: A modified cursor object that contains the document fields
             and the appended ``$recordId`` field.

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

## Example

The example uses this ``pizzas`` collection:

```javascript
db.pizzas.insertMany( [
   { type: "pepperoni", size: "small", price: 4 },
   { type: "cheese", size: "medium", price: 7 },
   { type: "vegan", size: "large", price: 8 }
] )
```

The following `~db.collection.find()` example uses
`~cursor.showRecordId()` to append the ``$recordId`` to the
``pizza`` document fields in the output:

```javascript
db.pizzas.find().showRecordId()
```

Example output:

```javascript
[
   {
      _id: ObjectId("62ffc70660b33b68e8f30435"),
      type: 'pepperoni',
      size: 'small',
      price: 4,
      '$recordId': Long("1")
   },
   {
      _id: ObjectId("62ffc70660b33b68e8f30436"),
      type: 'cheese',
      size: 'medium',
      price: 7,
      '$recordId': Long("2")
   },
   {
      _id: ObjectId("62ffc70660b33b68e8f30437"),
      type: 'vegan',
      size: 'large',
      price: 8,
      '$recordId': Long("3")
   }
]
```
