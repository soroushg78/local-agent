.. _transactions-write-atomicity:

# Atomicity and Transactions

In MongoDB, write operations are :term:`atomic <atomic operation>` on
the single-document level, even if modifying multiple values. For
parallel updates, each command ensures the query condition still
matches.

To prevent conflicts during concurrent updates, include the expected
current value in the update filter.

## Use Cases

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

Consider a collection with this document:

code-examples/tested/command-line/mongosh/crud-tutorials/atomicity/insert-document.snippet.insert-document.js
   :language: javascript
   :copyable: true
   :category: usage example

These update operations occur concurrently:

code-examples/tested/command-line/mongosh/crud-tutorials/atomicity/update-filter-atomicity.snippet.update-filter-atomicity.js
   :language: javascript
   :copyable: true
   :category: usage example

One update sets ``num_mflix_comments`` to ``90`` or ``100``. The
second update then fails to match ``{ num_mflix_comments: 80 }`` and
does not run.

> **Note:** 

   Filtering on a field you do not update can cause unexpected results
   during concurrent updates. Consider these operations:

   .. literalinclude:: /code-examples/tested/command-line/mongosh/crud-tutorials/atomicity/update-overwrite-risk.snippet.update-overwrite-risk.js
      :language: javascript
      :copyable: false
      :category: usage example

   Both updates match ``{ _id: 1 }``, so both run. The second update
   overwrites the first. The first client receives no warning that its
   update was lost.

To avoid conflicts when filtering on non-updated fields, use
`$inc`.

For example, consider the following concurrent update operations:

code-examples/tested/command-line/mongosh/crud-tutorials/atomicity/update-inc-atomicity.snippet.update-inc-atomicity.js
   :language: javascript
   :copyable: true
   :category: usage example

Both updates match ``{ _id: 1 }``. Because they increment rather than
set the value, they do not overwrite each other. The final
``num_mflix_comments`` is ``110``.

> **Note:** Store Unique Values

   To enforce uniqueness, create a :ref:`unique index
   <index-type-unique>`. This prevents duplicate data in inserts and
   updates. You can also create unique indexes on multiple fields. See
   `index-unique-create`.

## Details

This section describes additional details for multi-document
transactions.

## Learn More

`/core/read-isolation-consistency-recency`
