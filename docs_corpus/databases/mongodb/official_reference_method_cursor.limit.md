===============================

# cursor.limit() (mongosh method)

## Definition

.. method:: cursor.limit()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Use the `~cursor.limit()` method on a cursor to specify the maximum
   number of documents the cursor will return. `~cursor.limit()` is
   analogous to the ``LIMIT`` statement in a SQL database.

   .. note::

      You must apply `~cursor.limit()` to the cursor before
      retrieving any documents from the database.

   Use `~cursor.limit()` to maximize performance and prevent
   MongoDB from returning more results than required for processing.

   The `~cursor.limit()` method has the following prototype form:
   
   .. code-block:: javascript
   
      db.collection.find(<query>).limit(<number>)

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

### Supported Values

The behavior of `~cursor.limit()` is undefined for values less
than -2\ :sup:`31` and greater than 2\ :sup:`31`.

You must specify a numeric value for `~cursor.limit()`.

### Zero Value

A `~cursor.limit()` value of 0 (i.e. :method:`.limit(0)
<cursor.limit()>`) is equivalent to setting no limit. 

### Negative Values

A negative limit is similar to a positive limit but closes the cursor
after returning a single `batch` of results. As
such, with a negative limit, if the limited result set does not fit
into a single batch, the number of documents received will be less than
the specified limit. By passing a negative limit, the client indicates
to the server that it will not ask for a subsequent batch via
``getMore``.

### Using ``limit()`` with ``sort()``

If using `~cursor.limit()` with `~cursor.sort()`, be
sure to include at least one field in your sort that contains
unique values, before passing results to `~cursor.limit()`.

Sorting on fields that contain duplicate values may return an
inconsistent sort order for those duplicate fields over multiple
executions, especially when the collection is actively receiving writes.

The easiest way to guarantee sort consistency is to include the
``_id`` field in your sort query.

See :ref:`Consistent sorting with the sort() method
<sort-cursor-consistent-sorting>` for more information.

### Using ``limit()`` with ``skip()``

When you chain `~cursor.skip()` and `~cursor.limit()`, the
method chaining order does not affect the results. The server always
applies the skip operation based on the sort order before it applies the
limit on how many documents to return.

The following code example shows different chaining orders for
`~cursor.skip()` and `~cursor.limit()` that always produce
the same query results for the same data set:

```javascript
db.myColl.find().sort({_id: 1}).skip(3).limit(6);

db.myColl.find().sort({_id: 1}).limit(6).skip(3);
```
