==================================

# $exists (query predicate operator)

## Definition

.. query:: $exists

   The `$exists` operator matches documents that
   contain or do not contain a specified field, including documents 
   where the field value is ``null``.

   .. note:: 

      MongoDB ``$exists`` does **not** correspond to SQL operator
      ``exists``. For SQL ``exists``, see `$in`. 
      
      For {+fts+} ``exists``, see `exists-ref` 
      in the Atlas documentation.

## Compatibility

.. |operator-method| replace:: ``$exists``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

> **Note:** 

   `Expressions` do not support 
   the `$exists` operator. To check for the existence of a field in an 
   expression, you can use the `$type` aggregation
   operator to check if a field has a type of ``missing``.

   For more information, see `$type Existence Check`.

## Syntax

To specify an `$exists` expression, use the following prototype:

```javascript
{ field: { $exists: <boolean> } }
```

When ``<boolean>`` is true, `$exists` matches the documents that
contain the field, including documents where the field value is
``null``. If ``<boolean>`` is false, the query returns only the
documents that do not contain the field.

## Query Data on Atlas by Using {+fts+}

.. |search-operator| replace:: `exists-ref`
.. |manual-operator| replace:: `$exists`

For data stored in :atlas:`{+atlas+} </>`, you can use the 
:atlas:`{+fts+} </atlas-search>` |search-operator| 
operator when running `$search` queries. Running 
|manual-operator| after `$search` is less performant 
than running `$search` with the |search-operator|
operator.

To learn more about the {+fts+} version of this operator, 
see the |search-operator| operator in the Atlas documentation.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Exists and Not Equal To

Consider the following example:

code-examples/tested/command-line/mongosh/aggregation/expressions/exists/exists-and-not-equal.snippet.exists-and-not-equal.js
   :language: javascript
   :category: usage example

This query selects 5 documents in the ``movies`` collection
where the ``rated`` field exists *and* its value does not equal ``"R"`` or
``"PG-13"``.

### Null Values

The ``movies`` collection in the ``sample_mflix`` database contains
documents where some fields are present and others are missing. For
example, the ``rated`` field exists in 11,455 documents and is absent
from the remaining 9,894 documents.

### ``$exists: true``

The following query specifies the query predicate ``rated: { $exists: true }``:

code-examples/tested/command-line/mongosh/aggregation/expressions/exists/null-values.snippet.exists-with-null.js
   :language: javascript
   :category: usage example

The results consist of three documents that contain the field ``rated``:

code-examples/tested/command-line/mongosh/aggregation/expressions/exists/null-values-output.sh
   :language: javascript
   :category: example return object

### ``$exists: false``

The following query specifies the query predicate ``rated: { $exists: false }``:

code-examples/tested/command-line/mongosh/aggregation/expressions/exists/false.snippet.exists-false.js
   :language: javascript
   :category: usage example

The results consist of three documents that do not contain the field
``rated``:

code-examples/tested/command-line/mongosh/aggregation/expressions/exists/false-output.sh
   :language: javascript
   :category: example return object

### Use a Sparse Index to Improve ``$exists`` Performance

The following table compares ``$exists`` query performance using sparse
and non-sparse indexes:

Queries that use ``{ $exists: true }`` on fields that use a non-sparse 
index or that use ``{ $exists: true }`` on fields that are not indexed
examine all documents in a collection. To improve performance, create 
a `sparse index` on the ``field`` as shown in 
the following scenario:

#. The ``movies`` collection contains documents where the
   ``metacritic`` field is present in some documents and absent from
   others. Of the 21,349 documents, 6,964 have the ``metacritic``
   field and 14,385 do not.

#. Create a `sparse index` on the
   ``metacritic`` field:

   .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/expressions/exists/create-index.snippet.create-sparse-index.js
      :language: javascript
      :category: usage example

#. The following example counts the documents where the ``metacritic``
   field has a value (including null) and uses the :ref:`sparse index
   <index-type-sparse>`:

   .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/expressions/exists/metacritic.snippet.exists-true.js
      :language: javascript
      :category: usage example

   The example returns 6964. The operation does not count the documents that are
   missing the ``metacritic`` field.

> **Note:** 

   If you only need documents where the ``field`` has a non-null value,
   you:
   
   - Can use ``$ne: null`` instead of ``$exists: true``.
   - Do not need a `sparse index` on the
     ``field``.
   
   For example, using the ``movies`` collection:

   .. literalinclude:: /code-examples/tested/command-line/mongosh/aggregation/expressions/exists/metracritic-2.snippet.ne-null.js
      :language: javascript
      :category: usage example

   The example returns 6964. Documents that are missing the
   ``metacritic`` value or have a null ``metacritic`` value are not
   counted.

## Learn More

- `faq-developers-query-for-nulls`
- `$nin`
- `$in`
