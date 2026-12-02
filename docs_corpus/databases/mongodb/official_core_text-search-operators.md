.. _text-search-operators-onprem:
.. _text-search-operators-on-premises:

# $text Query Operators

## Query Framework

You can use the `$text` operator on a
collection with a `text index`.

``$text`` tokenizes the search string using whitespace and most
punctuation as delimiters, and performs a logical ``OR`` of all such
tokens in the search string.

For example, you could use the following query to find all stores
containing any terms from the list "coffee", "shop", and "java" in 
the ``stores`` `collection`:

```javascript
db.stores.find( { $text: { $search: "java coffee shop" } } )
```

Use the `$meta` query operator to obtain and sort by the
relevance score of each matching document. For example, to order a
list of coffee shops in order of relevance, run the following:

```javascript
db.stores.find(
   { $text: { $search: "coffee shop cake" } },
   { score: { $meta: "textScore" } }
).sort( { score: { $meta: "textScore" } } )
```

For more information on the `$text` and `$meta`
operators, including restrictions and behavior, see:

- `$text Reference Page`

- `$text Query Examples`

- `$meta as a projection operator`

## Aggregation Pipeline

When working with `aggregation` pipelines, use
`$match` with a ``$text`` expression. To sort the results in order of 
relevance score, use the `$meta` aggregation operator in the 
`$sort` stage.

For more information and examples, see `text-agg`.

:atlas:`{+fts+} </atlas-search>` provides the 
:atlas:`$search </reference/atlas-search/query-syntax/>`
aggregation stage to perform full-text search on your collections.

.. toctree::
   :titlesonly:
   :hidden:

   $text </reference/operator/query/text>
