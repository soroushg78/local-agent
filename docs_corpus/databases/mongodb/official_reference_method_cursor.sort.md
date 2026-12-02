==============================

# cursor.sort() (mongosh method)

## Definition

.. method:: cursor.sort(sort)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specifies the order in which the query returns matching documents.
   You must apply `~cursor.sort()` to the cursor before
   retrieving any documents from the database.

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

## Syntax

The `~cursor.sort()` method has the following parameter:

          
The ``sort`` parameter contains field and value pairs, in the
following form:

```javascript
{ field: value }
```

The sort document can specify :ref:`ascending or descending sort on
existing fields <sort-asc-desc>` or :ref:`sort on text score metadata
<sort-metadata>`.

## Behavior

### Limits

- You can sort on a maximum of 32 keys.
- Providing a sort pattern with duplicate fields causes an error. 

.. _sort-cursor-consistent-sorting:

### Sort Consistency

MongoDB does not store documents in a collection in a particular order.
When sorting on a field which contains duplicate values, documents
containing those values may be returned in any order.

The ``$sort`` operation is not a "stable sort," which means that documents
with equivalent sort keys are not guaranteed to remain in the same relative
order in the output as they were in the input.

If the field specified in the sort criteria does not exist in two documents, then
the value on which they are sorted is the same. The two documents may be returned
in any order.

If consistent sort order is desired, include at least one field in your
sort that contains unique values. The easiest way to guarantee this is
to include the ``_id`` field in your sort query.

The following examples use the ``restaurants`` collection in the
``sample_restaurants`` database, which contains documents with a
``borough`` field that has duplicate values.

The following command uses the `~cursor.sort()` method to sort
on the ``borough`` field:

code-examples/tested/command-line/mongosh/reference/sort/sort-inconsistent.snippet.sort-inconsistent.js
   :language: javascript
   :copyable: true

In this example, sort order may be inconsistent, since the ``borough``
field contains duplicate values. Documents are returned in alphabetical
order by ``borough``, but the order of those documents with duplicate
values for ``borough`` might not be the same across multiple executions
of the same sort.

To achieve a *consistent sort*, add a field which contains exclusively
unique values to the sort. The following command uses the
`~cursor.sort()` method to sort on both the ``borough`` field
and the ``_id`` field:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/sort/sort-consistent.snippet.sort-consistent.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/sort/sort-consistent-output.sh
   :language: javascript
```

Since the ``_id`` field is always guaranteed to contain exclusively
unique values, the returned sort order will always be the same across
multiple executions of the same sort.

> **Note:** 

   .. include:: /includes/8.0-non-existent-field-sort.rst

.. _sort-asc-desc:

### Ascending/Descending Sort

Specify in the sort parameter the field or fields to sort by and a
value of ``1`` or ``-1`` to specify an ascending or descending sort
respectively.

The following operation sorts the documents from the ``movies``
collection in the ``sample_mflix`` database, first by the ``year``
field in descending order and then by the ``title`` field in ascending
order:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/sort/sort-ascending-descending.snippet.sort-ascending-descending.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/sort/sort-ascending-descending-output.sh
   :language: javascript
```

When comparing values of different `BSON types` in
sort operations, MongoDB uses the following comparison order, from
lowest to highest:

#. MinKey (internal type)
#. Null
#. Numbers (ints, longs, doubles, decimals)
#. Symbol, String
#. Object
#. Array
#. BinData
#. ObjectId
#. Boolean
#. Date
#. Timestamp
#. Regular Expression
#. JavaScript Code
#. JavaScript Code with Scope
#. MaxKey (internal type)

For details on the comparison/sort order for specific types, see
`bson-types-comparison-order`.

.. _sort-metadata:

### Text Score Metadata Sort

> **Note:** 

   .. include:: /includes/text-search-legacy-atlas-section-main.rst

If you use `$text`, you can sort by descending relevance score
using the `{ $meta: "textScore" }` expression.

The following sample document specifies a descending sort by the
``"textScore"`` metadata:

```javascript
db.users.find(
   { $text: { $search: "operating" } },
   { score: { $meta: "textScore" }}  
).sort({ score: { $meta: "textScore" } })
```

The ``"textScore"`` metadata sorts in descending order.

For more information, see `$meta` for details.

.. _sort-by-array:

### Sort by an Array Field

When MongoDB sorts documents by an array-value field, the :term:`sort
key` depends on whether the sort is ascending or descending:

- In an ascending sort, the sort key is the lowest value in the array.
- In a descending sort, the sort key is the highest value in the
  array.

The query filter does not affect sort key selection.

For example, the following queries use the ``movies`` collection in
the ``sample_mflix`` database to sort documents by the ``genres``
array field in ascending and descending order:

code-examples/tested/command-line/mongosh/reference/sort/sort-array-ascending.snippet.sort-array-ascending.js
   :language: javascript
   :copyable: true

code-examples/tested/command-line/mongosh/reference/sort/sort-array-descending.snippet.sort-array-descending.js
   :language: javascript
   :copyable: true

In the ascending sort, MongoDB uses the first genre alphabetically as
the sort key. In the descending sort, MongoDB uses the last genre
alphabetically as the sort key.

### Filter and Sort by an Array Field

When you filter and sort by a field that contains an array, the filter
does not affect the value used as the :term:`sort key`. The sort
always considers all array values as potential sort keys.

For example, the following query finds movies with a genre that
is greater than ``"P"`` and sorts the results in ascending order:

code-examples/tested/command-line/mongosh/reference/sort/sort-array-filter.snippet.sort-array-filter.js
   :language: javascript
   :copyable: true

The sort is ascending, which means that the sort key is the lowest
value in the ``genres`` array, even if that value does not match
the filter ``{ genres: { $gt: "P" } }``.

> **Note:** Sort only by Matched Values

   To only consider matched values as potential sort keys, you can
   generate a new field containing the matched values and sort on that
   field. For more information, see these pipeline stages and
   expressions:

   - `$addFields`
   - `$filter`
   - `$sort`

.. _sort-index-use:

### Sort and Index Use

If the collection has an index that includes the sort fields, MongoDB
can use that index to obtain the results of a sort operation. In
`$or` queries, MongoDB may use multiple indexes to support a
single sort operation, because each clause of the ``$or`` expression can
use its own index.

If MongoDB cannot use an index or indexes to obtain the sort
order, MongoDB must perform an in-memory sort operation on the data.

Sort operations that use an index often have better performance than
in-memory sorts. For more information on creating indexes to support
sort operations, see `sorting-with-indexes`.

To check if MongoDB must perform an in-memory sort, append `cursor.explain()` to
the query and check the `explain results`. If the query plan
contains a ``SORT`` stage, then MongoDB must perform an in-memory sort operation.

To prevent in-memory sorts from consuming too much memory:

- Create an index to support the sort operation. See
  `/tutorial/sort-results-with-indexes` for more information and 
  examples. 

- Limit the amount of data to sort by using `cursor.limit()`
  with `cursor.sort()`. See `sort-limit-results` for more
  information and examples.

.. seealso::

   :limit:`Memory Limits on Sort Operations <Sort Operations>`

.. _sort-limit-results:

### Limit Results

You can use `~cursor.sort()` in conjunction with
`~cursor.limit()` to return the first (in terms of the sort
order) ``k`` documents, where ``k`` is the specified limit.

If MongoDB cannot obtain the sort order with an index scan, then MongoDB
uses a top-k sort algorithm. This algorithm buffers the first ``k``
results (or last, depending on the sort order) seen so far by the
underlying index or collection access. If the memory footprint of these
``k`` results exceeds 100 megabytes, MongoDB automatically writes
temporary files to disk unless the query specifies
`cursor.allowDiskUse()` with a value of ``false`` (in which
case, the query fails).

.. seealso::

   :limit:`Memory Limits on Sort Operations <Sort Operations>`

.. _sort-with-projection:

### Interaction with Projection

When an operation both sorts *and* :term:`projects <projection>` with
the same fields, MongoDB sorts on the original field values before applying the
projection. 

## Examples

The following examples use the ``movies`` collection in the
``sample_mflix`` database.

The following query returns movies without specifying a sort order:

code-examples/tested/command-line/mongosh/reference/sort/sort-no-order.snippet.sort-no-order.js
   :language: javascript
   :copyable: true

The query returns the documents in indeterminate order.

The following query specifies a sort on the ``runtime`` field in
descending order:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/sort/sort-runtime-desc.snippet.sort-runtime-desc.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/sort/sort-runtime-desc-output.sh
   :language: javascript
```

The following query sorts first by the ``imdb.rating`` field in
ascending order, and then by the ``title`` field in ascending order:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/sort/sort-imdb-rating.snippet.sort-imdb-rating.js
   :language: javascript

.. output:: /code-examples/tested/command-line/mongosh/reference/sort/sort-imdb-rating-output.sh
   :language: javascript
```

.. _return-storage-order:
.. _return-natural-order:

## Return in Natural Order

The `$natural` parameter returns items according to their
:term:`natural order` within the database. This ordering is an internal
implementation feature, and you should not rely on any particular
ordering of the documents.

> **Note:** 

   .. include:: /includes/natural-sort-7.0-breaking-change.rst

### Index Use

Queries that include a sort by `$natural` order do **not**
use indexes to fulfill the query predicate with the following
exception: If the query predicate is an equality condition on the
``_id`` field ``{ _id: <value> }``, then the query with the sort by
`$natural` order can use the ``_id`` index.

.. seealso::

   `$natural`
