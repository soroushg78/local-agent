.. _create-indexes-to-support-queries:

# Create Indexes to Support Your Queries

An index covers a query when the index contains all of the fields
scanned by the query. A covered query scans the index and not the
collection, which improves query performance.

Indexes can also partially support queries if a subset of the fields
queried are indexed.

## About this Task

A single collection can have a maximum of 64 indexes. However, too many
indexes can degrade performance before that limit is reached. For
collections with a high write-to-read ratio, indexes can degrade
performance because each insert must also update any indexes.

## Steps

.. procedure::
   :style: normal

   .. step:: Identify common queries

      To identify common query patterns in your application, use the
      `$queryStats` aggregation stage. ``$queryStats`` reports
      metrics for :term:`query shapes <query shape>`, which group
      queries based on shared fields.

   .. step:: Create indexes to support common queries

      After you know which fields your application frequently queries,
      you can create indexes to support queries on those fields. For
      more information, see `schema-design-indexes-examples`.

   .. step:: Analyze index use

      After your application begins using indexes, you can analyze your
      indexes' effectiveness. To see index statistics and usage, you
      can:
      
      - Use the `$indexStats` aggregation stage.
      - For MongoDB Atlas deployments, view :atlas:`Indexes
        </atlas-ui/indexes/#std-label-atlas-ui-view-indexes>` in the
        Atlas UI.

      Consider deleting unused indexes to improve application
      performance. For more information, see
      `unnecessary-indexes-antipattern`.

Repeat this procedure periodically to ensure that your indexes support
your current workload.

.. _schema-design-indexes-examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

> **Note:** 

   Documents in the ``movies`` collection contain additional fields not 
   shown here.

### Create a Single-Key Index

If your application only queries on a single key in a given collection,
then you need to create a single-key index for that collection. For
example, you can create an index on ``title`` in the ``movies``
collection:

code-examples/tested/command-line/mongosh/indexes/simple/create-simple-index/create-index.snippet.create-simple-index-movies.js
   :language: javascript
   :category: usage example

This index supports this query:

code-examples/tested/command-line/mongosh/indexes/simple/find-simple-index/find.snippet.find-simple-index-movies.js
   :language: javascript
   :category: usage example

.. _compound-key-indexes:

### Create a Compound Index

If your application performs queries on both a single key and multiple
keys, a `compound index` is more efficient
than a single-key index. For example, you can create an index on the
``year``, ``runtime``, and ``title`` fields:

code-examples/tested/command-line/mongosh/indexes/compound/create-compound-index/create-index.snippet.create-compound-index-movies.js
   :language: javascript
   :category: usage example  

### Index Prefixes

A compound index supports queries on index prefixes, which are the
beginning subsets of indexed fields. For example, the preceding index
supports this query:

code-examples/tested/command-line/mongosh/indexes/compound/find-compound-index-year-runtime/find.snippet.find-compound-index-title.js
   :language: javascript
   :category: usage example  

For more information and performance considerations on index prefixes,
see `compound-index-prefix`.

### Create Indexes to Support ``$text`` Queries

For data hosted on MongoDB, you can support full-text search with
{+fts+} indexes. To learn more, see :atlas:`Create a {+fts+}
Index </atlas-search/create-index/>`.

For self-managed (non-Atlas) deployments, MongoDB provides a ``text``
index type that supports searching for string content in a collection.
To learn more about self-managed text indexes, see
`index-feature-text`.

### Create Vector Search Indexes

Vector Search Indexes support queries on vector embeddings. To create
Vector Search Indexes, see :atlas:`Index Fields for Vector Search
</atlas-vector-search/vector-search-type/>`. 

### Index Use and Collation

## Learn More

- `esr-indexing-guideline`

- `collation`

- `read-operations-indexing`
