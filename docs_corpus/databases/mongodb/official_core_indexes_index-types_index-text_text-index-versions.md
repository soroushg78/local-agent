.. _text-index-versions:
.. _text-versions:

# Text Index Versions on Self-Managed Deployments

> **Note:** 
   
   MongoDB offers an improved full-text search solution, :atlas:`{+fts+} 
   </atlas-search/>`, and vector search solution, :atlas:`{+avs+} 
   </atlas-vector-search/vector-search-overview/>`. We recommend using 
   `{+fts+} indexes` or :ref:`{+avs+} indexes
   <avs-types-vector-search>`  instead of text indexes. 

Text indexes are available in the following versions:

## Change Index Version

> **Note:** 

   .. include:: /includes/indexes/index-version-callout.rst

To override the default version and specify a different version for your
text index, set the ``textIndexVersion`` option when you create an
index: 

```javascript
db.<collection>.createIndex( 
   { <field>: "text" }, 
   { "textIndexVersion": <version> } 
)
```

### Example

The following command creates a version 2 text index on the ``content``
field:

```javascript
db.test.createIndex(
   { "content": "text" },
   { "textIndexVersion": 2 }
 )
```
