.. _specify-index-name:

# Specify an Index Name

When you create an index, you can give the index a custom name. Giving
your index a name helps distinguish different indexes on your
collection. For example, you can more easily identify the indexes used
by a query in the query plan's `explain results`
if your indexes have distinct names.

To specify the index name, include the ``name`` option when you create
the index:

```javascript
db.<collection>.createIndex( 
   { <field>: <value> }, 
   { name: "<indexName>" } 
)
```

## About this Task

Before you specify an index name, consider the following:

- Index names must be unique. Creating an index with 
  the name of an existing index returns an error.

- You can't rename an existing index. Instead, you must :ref:`drop
  <drop-an-index>` and recreate the index with a new name.

### Default Index Names

If you don't specify a name during index creation, 
the system generates the name by concatenating each index key 
field and value with underscores. For example:

## Procedure

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

Create a text index on the ``name`` and ``text`` fields. Set the index
``name`` to ``CommentsTextIndex``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/indexes/specify-index-name/create-index.snippet.create-text-index-comments.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/indexes/specify-index-name/create-index-output.sh
   :language: javascript
```

## Results

After you create the index, you can use the
`db.collection.getIndexes()` method to get the index name:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/indexes/specify-index-name/get-indexes.snippet.get-comments-indexes.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/indexes/specify-index-name/get-indexes-output.sh
   :language: javascript
   :emphasize-lines: 15
```

## Learn More

- To learn how to create an index, see `manual-create-an-index`.
- For more information about index properties, see `index-properties`.
