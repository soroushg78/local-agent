================================================

# db.collection.dropSearchIndex() (mongosh method)

## Definition

.. method:: db.collection.dropSearchIndex()

.. versionadded:: 7.0 (*Also available starting in 6.0.7*)

.. |fts-index| replace:: :atlas:`{+fts+} index </atlas-search/atlas-search-overview/#fts-indexes>` or :atlas:`{+avs+} index </atlas-vector-search/vector-search-overview/>`

Deletes an existing |fts-index|.

.. |dbcommand| replace:: `dropSearchIndex` command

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
db.<collection>.dropSearchIndex(<name>)
```

## Command Fields

``dropSearchIndex()`` takes the following field:

  :header-rows: 1
  :widths: 20 20 20 80

  * - Field
    - Type
    - Necessity
    - Description

  * - ``name``
    - string
    - Required
    - Name of the search index to drop.

## Behavior

.. |method-name| replace:: ``dropSearchIndex()``
.. |method-name-title| replace:: ``dropSearchIndex()``

After you run |method-name|, there may be a delay between when you
receive a response from the command and when the index is deleted.

To see the status of your search indexes, use the
`$listSearchIndexes` aggregation stage. Once your index is
deleted, that index no longer appears in the ``$listSearchIndexes``
output.

## Access Control

If your deployment enforces access control, the user running the
``dropSearchIndex()`` method must have the
:authaction:`dropSearchIndex` privilege action on the database:

```javascript
{ resource: { database : true }, actions: [ "dropSearchIndex" ] }
```

The built-in :authrole:`dbAdmin` and :authrole:`readWrite` roles provide
the ``dropSearchIndex`` privilege. The following example grants the
``readWrite`` role on the ``qa`` database:

```javascript
db.grantRolesToUser(
   "<user>",
   [ { role: "readWrite", db: "qa" } ]
)
```

## Example

The following example deletes a search index named ``searchIndex01`` on
the ``movies`` collection:

```javascript
db.movies.dropSearchIndex("searchIndex01")
```
