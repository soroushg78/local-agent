.. _wildcard-index-restrictions:

# Wildcard Index Restrictions

This page describes limitations for wildcard indexes such as
incompatible properties and unsupported query patterns.

## Compound Wildcard Index Restrictions

`Compound wildcard indexes` have the
following restrictions:

- A compound wildcard index can only have one wildcard term.

  For example, you cannot specify the following index:

  .. code-block:: javascript
     :copyable: false

     { userID: 1, "object1.$**": 1, "object2.$**": 1 }

- The non-wildcard terms in a compound wildcard index must be single key
  terms. `Multikey` index terms are not
  permitted.

- You can only specify the ``wildcardProjection`` option when the
  wildcard field is ``$**``. You cannot use ``wildcardProjection`` when
  you specify a field path for the wildcard index term.

  This is a valid definition: 

  .. code-block:: javascript

     {
        key: { "$**": 1 },
        name: "index_all_with_projection",
        wildcardProjection: {
           "someFields.name": 1,
           "otherFields.values": 1
        }
     }

  This is an invalid definition: 
  
  .. code-block:: javascript
     :copyable: false

     {
        key: { "someFields.$**": 1 },
        name: "invalid_index",
        wildcardProjection: {
           "someFields.name": 1,
           "otherFields.values": 1
        }
     }

- The ``_id`` field is omitted by default. If you need the ``_id``
  field:
  
  - Specify a wildcard index as ``$**``.
  - Include the ``_id`` field in the ``wildcardProjection`` with ``_id:
    1``.

  .. code-block:: javascript
   
     db.studentGrades.createIndex(
        {
           "$**": 1,
        },
        { 
           wildcardProjection: {
              _id: 1,
              exams: 1, 
              extraCredit: 1
           }
        }
     )

- You cannot include the same field in the wildcard fields and the
  regular fields. To exclude fields from the wildcard pattern, use a
  ``wildcardProjection`` with exclusion rules.

  .. code-block:: javascript
   
     db.studentGrades.createIndex(
        {
           exams: 1,
           "$**": 1,
           homeworks: 1
        },
        { 
           wildcardProjection: {
              exams: 0, 
              homeworks: 0
           }
        }
     )

### wildcardProjection Validation Rules

Starting in MongoDB 8.3 (and 8.2.4, 8.0.18, 7.0.29), stricter validation
rules apply to ``wildcardProjection`` in compound wildcard indexes to
prevent invalid configurations.

Existing indexes that do not meet the new validation requirements
continue to function, but you cannot create new indexes that don't meet
these requirements.

When using ``wildcardProjection`` with compound wildcard indexes, the
following rules apply:

     

## Incompatible Index Properties

Wildcard indexes do not support:

- `2d (Geospatial) indexes`
- `2dsphere (Geospatial) indexes`
- `Hashed indexes`
- `Time to Live (TTL) indexes`
- `Text indexes`
- `Unique indexes`

Wildcard indexes are `sparse` indexes. They do
not support queries when an indexed field does not exist. A wildcard
index will index the document if the wildcard field has a ``null``
value.

Starting in MongoDB 7.0, wildcard indexes support ascending (``1``) and
descending (``-1``) sort order. Earlier versions only supported
ascending order.

## Incompatible Index Types

You cannot create the following index types using wildcard syntax
(``$.**``):

- `2d (Geospatial)`
- `2dsphere (Geospatial)`
- `Hashed`

> **Note:** Disambiguation

   Wildcard Indexes are distinct from and incompatible with
   `create-wildcard-text-index`. Wildcard indexes cannot support
   queries using the `$text` operator.

## Shard Key

You cannot use a wildcard index as a :ref:`shard key index
<sharding-shard-key-indexes>`.

## _id Fields

## Unsupported Query Patterns

Wildcard indexes cannot support the following query patterns:

### Array Field is Not Equal to ``null``

If a given field is an array in any document in the collection, 
wildcard indexes cannot support queries for documents where that 
field is not equal to ``null``.

For example, consider an ``inventory`` collection with a wildcard index
on ``product_attributes``. The wildcard index **cannot** support the
following queries if ``product_attributes.tags`` is an array in any
document in the collection:

```javascript
db.inventory.find( { $ne : [ "product_attributes.tags", null ] } )

db.inventory.aggregate( [
   { 
      $match : { $ne : [ "product_attributes.tags", null ] }
   }
] )
```

### Equality Matches on Documents and Arrays

Wildcard indexes store entries for the contents of a document or array,
not the document or array itself. Therefore, wildcard indexes cannot
support exact equality matches on documents or arrays.

For example, consider an ``inventory`` collection with a wildcard index
on ``product_attributes``. The wildcard index cannot support the
following queries:

```javascript
db.inventory.find(
   {
      "product_attributes" : { "price" : 29.99 }
   }
)

db.inventory.find(
   { 
      "product_attributes.tags" : [ "waterproof", "fireproof" ]
   }
)
```

> **Note:** 

    Wildcard indexes **can** support queries where the field equals an
    empty document ``{}``.

Similarly, wildcard indexes cannot support exact **inequality** matches
on documents and arrays. For example, a wildcard index on
``product_attributes`` cannot support the following queries:

```javascript
db.inventory.aggregate( [
   { 
      $match : { 
         $ne : [ "product_attributes", { "price" : 29.99 } ]
      }
   }
] )

db.inventory.aggregate( [
   { 
      $match : {
         $ne : [ "product_attributes.tags", [ "waterproof", "fireproof" ] ]
      }
   }
] )
```

### Field Does Not Exist

Wildcard indexes are `sparse` and do not index
empty fields. Therefore, wildcard indexes cannot support queries for
documents where a field does not exist.

For example, consider an ``inventory`` collection with a wildcard index
on ``product_attributes``. The wildcard index cannot support the
following queries:

```javascript
db.inventory.find(
   { 
      "product_attributes" : { $exists : false }
   }
)

db.inventory.aggregate( [
  {
     $match : {
        "product_attributes" : { $exists : false }
     }
  }
] )
```

.. _wildcard-restrictions-multifield-predicate:

### Multi-Field Query Predicates

In the case that a single wildcard index could support multiple query fields, 
MongoDB can only use the wildcard index to support one of the query fields.

For example, consider an ``inventory`` collection with a wildcard index
on ``product_attributes``. The wildcard index cannot support all of the
predicates in the following query:

```javascript
db.inventory.find(
   {
      "product_attributes.price": { $gt: 20 },
      "product_attributes.material": "silk",
      "product_attributes.size": "large"
   }
)
```

Instead, MongoDB uses the wildcard index to support only one of the query 
predicates. MongoDB automatically chooses which predicate to support based 
on relevant wildcard index paths. The unsupported query predicates are
shown in the :data:`~explain.queryPlanner.rejectedPlans` of the
`explain results`.

This is also true for compound wildcard indexes. The wildcard term of a compound
index can only support one query predicate, although the non-wildcard terms
can support the remaining predicates.

> **Note:** $or Behavior

   MongoDB may use the same wildcard index to support each independent
   argument of the query `$or` or aggregation `$or`
   operators.

.. _wc-index-sort:
.. _wildcard-index-sort:

### Queries with Sort

MongoDB can use a wildcard index for satisfying the 
`~cursor.sort()` **only if** all of the following are true:

- The query planner selects the wildcard index for satisfying the
  query predicate.

- The `~cursor.sort()` specifies **only** the query predicate
  field.

- The specified field is never an array.

If the above conditions are not met, MongoDB cannot use the wildcard
index for the sort. MongoDB does not support `~cursor.sort`
operations that require a different index from that of the query
predicate.

Consider the following wildcard index on the ``products`` collection:

```javascript
db.products.createIndex( { "product_attributes.$**" : 1 } )
```

The following operation queries for a single field 
``product_attributes.price`` and sorts on that same field:

```javascript
db.products.find(
  { "product_attributes.price" : { $gt : 10.00 } },
).sort(
  { "product_attributes.price" : 1 }
)
```

Assuming that the specified ``price`` is never an array, MongoDB
can use the ``product_attributes.$**`` wildcard index for satisfying 
both the `~db.collection.find()` and `~cursor.sort()`.
