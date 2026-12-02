==================================================

# db.collection.createSearchIndex() (mongosh method)

## Definition

.. method:: db.collection.createSearchIndex()

.. versionadded:: 7.0 (*Also available starting in 6.0.7*)

.. |fts-index| replace:: :atlas:`{+fts+} index </atlas-search/atlas-search-overview/#fts-indexes>` or :atlas:`{+avs+} index </atlas-vector-search/vector-search-overview/>`

Creates an |fts-index| on a specified collection or view.

.. |dbcommand| replace:: `createSearchIndexes` command

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for database commands or language-specific drivers,
   such as Node.js. 

   For the database command, see the |dbcommand|.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

## Compatibility

This method is available in deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise` deployments
  running version 8.2 or later with the
  `{+k8s-op-short+}`
- `MongoDB Community` deployments
  running version 8.2 or later

To learn more about self-managed deployments, see
`{+fts+} on Self-Managed Deployments`.

## Syntax

Command syntax:

```javascript
db.<collection>.createSearchIndex(
   <name>,
   <type>,
   {
      <definition>
   }
)
```

## Command Fields

``createSearchIndex()`` takes these fields:

  :header-rows: 1
  :widths: 20 20 20 80

  * - Field
    - Type
    - Necessity
    - Description

  * - ``name``
    - string
    - Optional
    - Name of the search index to create.
      
      You cannot create multiple indexes with the same name on a single
      collection.

      If you do not specify a ``name``, the index is named ``default``.

  * - ``type``
    - string
    - Optional
    - .. include:: /includes/atlas-search-commands/field-definitions/type.rst
  
  * - ``definition``
    - document
    - Required
    - Document describing the index to create. The ``definition`` syntax
      depends on whether you create a standard search index or a Vector
      Search index. For the ``definition`` syntax, see:
      
      - `search-index-definition-create-mongosh`
      - `vector-search-index-definition-create-mongosh`

.. _search-index-definition-create-mongosh:

### Search Index Definition Syntax

The search index definition takes the following fields:

```javascript
{
   analyzer: "<analyzer-for-index>", 
   searchAnalyzer: "<analyzer-for-query>", 
   mappings: { 
      dynamic: <boolean>,
      fields: { <field-definition> } 
   },
   analyzers: [ <custom-analyzer> ],
   storedSource: <boolean> | {
      <stored-source-definition>
   },
   synonyms: [ {
      name: "<synonym-mapping-name>",
      source: {
         collection: "<source-collection-name>"
      },
      analyzer: "<synonym-mapping-analyzer>"
   } ]
}
```

.. _vector-search-index-definition-create-mongosh:

### Vector Search Index Definition Syntax

The vector search index definition takes the following fields:

```javascript
{
  "fields": [ 
    {
      "type": "vector" | "filter",
      "path": "<field-to-index>",
      "numDimensions": <number-of-dimensions>,
      "similarity": "euclidean" | "cosine" | "dotProduct"
    }
  ]
}
```

For explanations of vector search index definition fields, see
`avs-types-vector-search`.

## Behavior

.. |method-name| replace:: ``createSearchIndex()``
.. |method-name-title| replace:: ``createSearchIndex()``

|method-name-title| triggers an index build. There may be a delay
between when you receive a response from the command and when the index
is ready.

To see the status of your search indexes, use the
`$listSearchIndexes` aggregation stage.

## Access Control

If your deployment enforces access control, the user running
|method-name| must have the :authaction:`createSearchIndexes` privilege
action on the database or collection:

```javascript
{
   resource: {
      db : <database>,
      collection: <collection>
   },
   actions: [ "createSearchIndexes" ]
}
```

The built-in :authrole:`readWrite` role provides the
``createSearchIndexes`` privilege. The following example grants
``accountUser01`` the ``readWrite`` role on the ``products`` database:

```javascript
db.grantRolesToUser(
   "accountUser01",
   [ { role: "readWrite", db: "products" } ]
)
```

## Examples

### Create a Search Index on All Fields

The following example creates a search index named ``searchIndex01`` on
the ``movies`` collection:

```javascript
db.movies.createSearchIndex(
   "searchIndex01",
   { mappings: { dynamic: true } }
)
```

The index definition specifies ``mappings: { dynamic: true }``, which
means that the index contains all fields in the collection that have
`supported data types`.

### Create a Search Index with a Language Analyzer

A language analyzer introduces stop-words, which are words that are not
significant enough to be indexed.

The following example creates a search index named ``frenchIndex01`` on
the ``cars`` collection, and specifies the ``lucene.french`` analyzer on
the ``fr`` field:

```javascript
db.cars.createSearchIndex(
   "frenchIndex01",
   {
      mappings: {
         fields: {
            subject: {
               fields: {
                  fr: {
                     analyzer: "lucene.french",
                     type: "string"
                  }
               },
               type: "document"
            }
         }
      }
   }
)
```

To learn more about language analyzers, see
`ref-language-analyzers`.

### Create a Search Index with the Default Name

The following ``createSearchIndex()`` method only specifies the index
definition and omits the index name. The command creates a search index
with the name ``default`` on the ``food`` collection:

```javascript
db.food.createSearchIndex(
   {
      mappings: {
         fields: {
            title: {
               type: "string"
            }
         }
      }
   }
)
```

### Create a Vector Search Index

The following example creates a vector search index named
``vectorSearchIndex01`` on the ``movies`` collection:

```javascript
db.movies.createSearchIndex(
   "vectorSearchIndex01",
   "vectorSearch",
   {
      fields: [
         {
            type: "vector",
            numDimensions: 1,
            path: "genre",
            similarity: "cosine"
         }
      ]
   }
)
```

The vector search index contains one dimension and indexes the ``genre``
field.

## Learn More

- `$vectorSearch` aggregation stage

- `Tutorial: Semantic Search`

- :atlas:`{+avs+} Changelog </atlas-vector-search/changelog/>`
