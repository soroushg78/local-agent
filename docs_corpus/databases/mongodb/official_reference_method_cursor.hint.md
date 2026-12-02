.. _cursor-hint:

# cursor.hint() (mongosh method)

## Definition

.. method:: cursor.hint(index)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Call this method on a query to override MongoDB's default index
   selection and `query optimization process`.
   Use `db.collection.getIndexes()` to return the list of
   current indexes on a collection.

   The `cursor.hint()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80

      * - Parameter

        - Type

        - Description

      * - ``index``

        - string or document

        - The index to "hint" or force MongoDB to use when performing the query.
          Specify the index either by the index name or by the index
          specification document.

          You can also specify ``{ $natural : 1 }`` to force the query to perform a 
          forwards collection scan, or ``{ $natural : -1 }`` for a reverse 
          collection scan.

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

## Behavior

- When an `index filter` exists for the query
  shape, MongoDB ignores the `~cursor.hint()`.

- .. include:: /includes/fact-hint-text-query-restriction.rst

- If you use `~cursor.hint()` on a :doc:`hidden index
  </core/index-hidden>` or an index that doesn't exist, the operation
  returns an error.

- On a :term:`time series collections <time series collection>`, you
  can only specify hints using the index name, not the index key
  pattern.

- .. include:: /includes/hints-precedence.rst

### $natural

.. operator:: $natural

Use ``$natural`` in conjunction with ``cursor.hint()`` to perform a
collection scan to return documents in :term:`natural order`.

For usage, see `hint-collection-scans`.

> **Note:** 

   .. include:: /includes/natural-sort-7.0-breaking-change.rst

## Examples

### Specify an Index

The following example returns all documents in the collection named
``users`` using the index on the ``age`` field.

```javascript
db.users.find().hint( { age: 1 } )
```

You can also specify the index using the index name:

```javascript
db.users.find().hint( "age_1" )
```

.. _hint-collection-scans:

### Force Collection Scans

You can specify ``{ $natural : 1 }`` to force the query to perform a forwards
collection scan:

```javascript
db.users.find().hint( { $natural : 1 } )
```

You can also specify ``{ $natural : -1 }`` to force the query to perform a 
reverse collection scan:

```javascript
db.users.find().hint( { $natural : -1 } )
```

.. seealso::

   - `/indexes`
   - `/core/query-plans`
   - `index-filters`
