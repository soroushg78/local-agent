==================================================

# db.collection.updateSearchIndex() (mongosh method)

## Definition

.. method:: db.collection.updateSearchIndex()

.. versionadded:: 7.0 (*Also available starting in 6.0.7*)

.. |fts-index| replace:: :atlas:`{+fts+} index </atlas-search/atlas-search-overview/#fts-indexes>` or :atlas:`{+avs+} index </atlas-vector-search/vector-search-overview/>`

Updates an existing |fts-index|.

.. |dbcommand| replace:: `updateSearchIndex` command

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
db.<collection>.updateSearchIndex(
   <name>,
   {
      <definition>
   }
)
```

## Command Fields

``updateSearchIndex()`` takes these fields:

  :header-rows: 1
  :widths: 20 20 20 80

  * - Field
    - Type
    - Necessity
    - Description

  * - ``name``
    - string
    - Required
    - Name of the search index to update.

  * - ``definition``
    - document
    - Required
    - Document describing the index to create. The ``definition`` syntax
      depends on whether you create a standard search index or a Vector
      Search index. For the ``definition`` syntax, see:
      
      - `search-index-definition-update`
      - `vector-search-index-definition-update`

.. _search-index-definition-update:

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

.. _vector-search-index-definition-update:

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

.. |method-name| replace:: ``updateSearchIndex()``
.. |method-name-title| replace:: ``updateSearchIndex()``

|method-name-title| triggers an index build with the new index
definition. There may be a delay between when you receive a response
from the command and when the updated index is ready.

The old index definition can still support queries while the new index
is being built. Once the new index finishes building, the old index is
no longer usable. To see the status of your search indexes, use the
`$listSearchIndexes` aggregation stage.

## Access Control

If your deployment enforces access control, the user running
|method-name| must have the :authaction:`updateSearchIndex` privilege
action on the database or collection:

```javascript
{
   resource: {
      db : <database>,
      collection: <collection>
   },
   actions: [ "updateSearchIndex" ]
}
```

The built-in :authrole:`readWrite` and :authrole:`restore` roles provide
the ``updateSearchIndex`` privilege. The following example grants the
``readWrite`` role on the ``qa`` database:

```javascript
db.grantRolesToUser(
   "<user>",
   [ { role: "readWrite", db: "qa" } ]
)
```

## Example

The following example creates a new {+fts+} index and then updates that
index.

#. Create a search index named ``searchIndex01`` on the ``movies``
   collection:

   .. code-block:: javascript

      db.movies.createSearchIndex(
         "searchIndex01",
         {
            mappings: { dynamic: true },
            storedSource: {
               exclude: [ "imdb.rating" ]
            }
         }
      )

#. Update the ``searchIndex01`` index:

   .. code-block:: javascript

      db.movies.updateSearchIndex(
         "searchIndex01",
         {
            mappings: { dynamic: true },
            storedSource: {
               exclude: [ "movies" ]
            }
         }
      )
