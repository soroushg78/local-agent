.. _2dsphere-index-versions:

# 2dsphere Index Versions

2dsphere indexes are available in the following versions:

## Change Index Version

> **Note:** 

   .. include:: /includes/indexes/index-version-callout.rst

To override the default version and specify a different version for your
2dsphere index, set the ``2dsphereIndexVersion`` option when you create
an index:

```javascript
db.<collection>.createIndex( 
   { <field>: "2dsphere" }, 
   { "2dsphereIndexVersion": <version> } 
)
```

### Example

The following command creates a version 2 2dsphere index on the
``address`` field:

```javascript
db.test.createIndex(
   { "address": "2dsphere" },
   { "2dsphereIndexVersion": 2 }
 )
```
