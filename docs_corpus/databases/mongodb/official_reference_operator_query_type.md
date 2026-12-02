================================

# $type (query predicate operator)

## Definition

.. query:: $type

   `$type` selects documents where the *value* of the
   ``field`` is an instance of the specified :term:`BSON` type(s).
   Querying by data type is useful for
   unstructured data where data types aren't predictable.

## Compatibility

.. |operator-method| replace:: ``$type``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

A `$type` expression for a single :term:`BSON` type has
the following syntax:

```javascript
{ field: { $type: <BSON type> } }
```

You can specify either the number or alias for the :ref:`BSON
type<document-type-available-types>`.

The `$type` expression can also accept an array of :term:`BSON`
types and has the following syntax:

```javascript
{ field: { $type: [ <BSON type1> , <BSON type2>, ... ] } }
```

The above query matches documents where the ``field`` value is
any of the listed types. The types specified in the array can be
either numeric or string aliases.

For an example, see `document-querying-by-multiple-data-types`.

`document-type-available-types` describes the BSON types and
their corresponding numeric and string aliases.

.. seealso::

   - `$isNumber` - checks if the argument is a number.

   - `$type (Aggregation)` - returns the BSON type
     of the argument.

## Behavior

`$type` returns documents where the BSON type of the ``field``
matches the BSON type passed to `$type`. 

### Arrays

For documents where ``field`` is an array, `$type` returns
documents in which at least one array element matches a type passed to
`$type`.

Queries for ``$type: "array"`` return documents where the field itself is 
an array.

.. _document-type-available-types:

### Available Types

The `$type` operator accepts string aliases
for the BSON types in addition to the numbers corresponding to the BSON
types.

`$type` supports the ``number`` alias, which matches against
the following :term:`BSON` types:

- :bsontype:`double <Double>`
- :bsontype:`32-bit integer <Int32>`
- :bsontype:`64-bit integer <Int64>`
- :bsontype:`decimal <Decimal128>`

For examples, see `query-type-examples`.

.. seealso::

   `$isNumber`

### MinKey and MaxKey

:bsontype:`MinKey` and :bsontype:`MaxKey`
are used in comparison operations and exist primarily for internal use.
For all possible :term:`BSON` element values, ``MinKey`` is always the
smallest value, and ``MaxKey`` is always the greatest value.

Querying for ``minKey`` or ``maxKey`` with `$type` only returns
fields that match the special ``MinKey`` or ``MaxKey`` values.

For example, the following ``data`` collection has these documents
with ``MinKey`` and ``MaxKey``:

code-examples/tested/command-line/mongosh/operators/type/type-data-setup.snippet.type-data-setup.js
   :language: javascript
   :category: usage example

The following query returns the document with ``_id: 1``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-data-find-minkey.snippet.type-data-find-minkey.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-data-find-minkey-output.sh
   :language: javascript
```

The following query returns the document with ``_id: 2``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-data-find-maxkey.snippet.type-data-find-maxkey.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-data-find-maxkey-output.sh
   :language: javascript
```

.. _query-type-examples:

## Examples

.. _document-querying-by-data-type:

### Querying by Data Type

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The ``movies`` collection stores IMDb ratings in the
``imdb.rating`` field. Most documents store ``imdb.rating`` as a
``double``, but some documents store it as an empty ``string``
(``""``).

The following queries return documents from 2013 where
``imdb.rating`` is the :term:`BSON` type ``string``.

This query specifies the type with the number of the :ref:`BSON type
<document-type-available-types>`. 

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-imdb-string.snippet.type-query-imdb-string-numeric.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-imdb-string-output.sh
   :language: javascript
```

This query specifies the type with the alias of the BSON type:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-imdb-string.snippet.type-query-imdb-string-alias.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-imdb-string-output.sh
   :language: javascript
```

The following query uses the ``number`` alias to return documents
where ``imdb.rating`` is the :term:`BSON` type ``double``, ``int``,
or ``long``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-number-alias.snippet.type-query-number-alias.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-number-alias-output.sh
   :language: javascript
```

.. _document-querying-by-multiple-data-types:

### Querying by Multiple Data Types

The following queries return documents where ``imdb.rating`` is the :term:`BSON`
type ``string`` or ``double``. The first query uses numeric aliases and the
second query uses string aliases.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-multiple-types.snippet.type-query-multiple-types-numeric.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-multiple-types-output.sh
   :language: javascript
```

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-multiple-types.snippet.type-query-multiple-types-alias.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-multiple-types-output.sh
   :language: javascript
```

.. _document-querying-by-array-type:

### Querying by Array Type

The ``movies`` collection stores film genres in the ``genres``
field as an array. The following query returns documents where
the ``genres`` field is an array:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-query-array.snippet.type-query-array.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-query-array-output.sh
   :language: javascript
```

.. _document-querying-by-MinKey-And-MaxKey:

### Querying by MinKey and MaxKey

The folllowing examples use the ``restaurants`` collection that uses ``minKey``
for any grade that is a failing grade:

code-examples/tested/command-line/mongosh/operators/type/type-restaurants-setup.snippet.type-restaurants-insert-minkey.js
   :language: javascript
   :category: usage example

And ``maxKey`` for any grade that is the highest passing grade:

code-examples/tested/command-line/mongosh/operators/type/type-restaurants-setup.snippet.type-restaurants-insert-maxkey.js
   :language: javascript
   :category: usage example

The following query returns any restaurant whose ``grades.grade`` field
contains ``minKey`` *or* is an array containing an element of
the specified type:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-restaurants-find-minkey.snippet.type-restaurants-find-minkey.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-restaurants-find-minkey-output.sh
   :language: javascript
```

The following query returns any restaurant whose ``grades.grade`` field
contains ``maxKey`` *or* is an array containing an element of
the specified type:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/type/type-restaurants-find-maxkey.snippet.type-restaurants-find-maxkey.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/type/type-restaurants-find-maxkey-output.sh
   :language: javascript
```

## Learn More

- `faq-developers-query-for-nulls`
- `db.collection.find()`
- `bson-types`
