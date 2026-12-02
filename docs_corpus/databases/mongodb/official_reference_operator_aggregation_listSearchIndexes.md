======================================

# $listSearchIndexes (aggregation stage)

## Definition

.. pipeline:: $listSearchIndexes

.. versionadded:: 7.0 (*Also available starting in 6.0.7*)

.. |fts-indexes| replace:: :atlas:`{+fts+} indexes </atlas-search/atlas-search-overview/#fts-indexes>`

Returns information about existing |fts-indexes| on a specified
collection or view. 

## Syntax

Command syntax:

```javascript
db.<collection>.aggregate(
   [
      {
         $listSearchIndexes:
            {
               id: <indexId>,
               name: <indexName>
            }
      }
   ]
)
```

## Command Fields

``$listSearchIndexes`` takes either of the following fields:

  :header-rows: 1
  :widths: 20 20 20 80

  * - Field
    - Type
    - Necessity
    - Description

  * - ``id``
    - string
    - Optional
    - The id of the index to return information about.

  * - ``name``
    - string
    - Optional
    - The name of the index to return information about.
    

You cannot specify both ``id`` and ``name``. If you omit both the ``id``
and ``name`` fields, ``$listSearchIndexes`` returns information about
all {+fts+} indexes on the collection.

## Access Control

.. |method-name| replace:: ``$listSearchIndexes``

If your deployment enforces access control, the user running
|method-name| must have the :authaction:`listSearchIndexes` privilege
action on the database or collection:

```javascript
{
   resource: {
      db : <database>,
      collection: <collection>
   },
   actions: [ "listSearchIndexes" ]
}
```

The built-in :authrole:`read` role provides the the
``listSearchIndexes`` privilege. The following example grants the
``read`` role on the ``qa`` database:

```javascript
db.grantRolesToUser(
   "<user>",
   [ { role: "read", db: "qa" } ]
)
```

## Output

.. |status-link| replace:: `search-index-status-aggregation`

.. |index-details-link| replace:: `search-index-details-aggregation`

.. |synonym-detail-link| replace:: `search-mapping-details-aggregation`

|method-name| returns an array of documents. Each document in the array
contains the following fields:

.. _search-index-details-aggregation:

### Index Status Details

The following table describes the embedded fields of the following
documents:
- ``statusDetail.[mongot].mainIndex``
- ``statusDetail.[mongot].stagedIndex``

The fields describe the index status on a specific ``mongot``.

.. _search-mapping-details-aggregation:

### Synonym Mapping Details

The following table describes the embedded fields of the following
objects:

- ``statusDetail.mainIndex.synonymMappingStatusDetails.<synonymMapping>``
- ``statusDetail.stagedIndex.synonymMappingStatusDetails<synonymMapping>``

.. _search-index-status-aggregation:

### {+fts+} Index Statuses

The ``status`` field in the |method-name| output can be one of the
following:

.. _listSearchIndexes-quarantined-indexes:

### Quarantined Indexes

If ``mongot`` cannot parse an index definition that it previously
stored to disk, it quarantines the index. An index definition can
become unparseable after a rollback to
an earlier ``mongot`` version that is incompatible with the
definition. Quarantine does not occur during standard version
upgrades.

A quarantined index reports a ``status`` of ``FAILED`` and a
``queryable`` value of ``false``, and the index status details
describe the parse error, prefixed with ``INIT_PARSE_FAILURE:``.
Queries against a quarantined index return an error. All other
indexes continue to serve queries.

To recover a quarantined index, take one of the following actions:

- Update the index definition with
  `db.collection.updateSearchIndex()`. ``mongot`` rebuilds the
  index from the new definition. The index does not serve queries
  until the rebuild completes.

- Delete the index with `db.collection.dropSearchIndex()`.

- Revert to a ``mongot`` version that is compatible with the index
  definition. ``mongot`` retains the quarantined index on disk, so
  the index resumes from its previous state without a rebuild. The
  index might not become queryable immediately if it was not
  queryable before the rollback or if it has fallen significantly
  behind.

### Errors

.. versionchanged:: 7.1

   This command throws an error when not executed on Atlas.

   .. io-code-block::

      .. input::
         :language: javascript

         db.names.aggregate( [
            { $listSearchIndexes: { } }
         ] )

      .. output::

         MongoServerError: PlanExecutor error during aggregation :: caused by :: Search index commands are only supported with Atlas.

   In previous releases, this command returns an empty result when not executed 
   on Atlas.

## Examples

.. tabs-drivers::

   .. tab::
      :tabid: shell

      These examples demonstrate how to perform the following actions:

      - `listSearchIndexes-examples-return-all`

      - `listSearchIndexes-examples-return-by-name`

      - `listSearchIndexes-examples-return-by-id`

      .. _listSearchIndexes-examples-return-all:

      Return All Search Indexes

      The following example returns all {+fts+} indexes on the ``movies``
      collection:

      .. code-block:: javascript

         db.movies.aggregate(
            [
               {
                  $listSearchIndexes: { }
               }
            ]
         )

      Sample output:

      .. include:: /includes/atlas-search-commands/command-output/examples/multi-doc-example-output.rst

      .. _listSearchIndexes-examples-return-by-name:

      Return a Single Search Index by Name

      The following example returns the index named ``synonym-mappings`` on
      the ``movies`` collection:

      .. code-block:: javascript

         db.movies.aggregate(
            [
               {
                  $listSearchIndexes:
                     {
                        name: "synonym-mappings"
                     }
               }
            ]
         )

      Sample output:

      .. include:: /includes/atlas-search-commands/command-output/examples/single-doc-synonyms-example-output.rst

      .. _listSearchIndexes-examples-return-by-id:

      Return a Single Search Index by id

      The following example returns the search index with the provided ``id`` value:

      .. code-block:: javascript

         db.movies.aggregate(
            [
               {
                  $listSearchIndexes:
                     {
                        id: "6524096020da840844a4c4a7"
                     }
               }
            ]
         )

      Sample output:

      .. include:: /includes/atlas-search-commands/command-output/examples/single-doc-default-example-output.rst

   .. tab::
      :tabid: nodejs

      To use the {+node-driver-full+} to add a ``$listSearchIndexes`` stage to
      an aggregation pipeline, use the ``$listSearchIndexes`` operator in a
      pipeline object.
      
      .. note::

         The Node.js driver provides a helper method, `listSearchIndexes(),
         <{+node-api-docs+}/classes/Collection.html#listSearchIndexes>`__ that
         performs the same operation as the ``$listSearchIndexes`` pipeline
         stage. To learn more, see the :driver:`Indexes
         </node/current/indexes/#list-search-indexes/>` page in the
         {+node-driver-full+} documentation.

      Return All Search Indexes

      The following example returns all {+fts+} indexes on a collection:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listSearchIndexes
         :end-before: //end listSearchIndexes
         :language: javascript
         :dedent: 2

      Return a Single Search Index by Name

      The following example returns the index named ``synonym-mappings``:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listSearchIndexesName
         :end-before: //end listSearchIndexesName
         :language: javascript
         :dedent: 2

      Return a Single Search Index by id

      The following example returns the search index with the provided ``id`` value:

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start listSearchIndexesID
         :end-before: //end listSearchIndexesID
         :language: javascript
         :dedent: 2

## Learn More

To use a ``mongosh`` method to view {+fts+} indexes, see
`db.collection.getSearchIndexes()`.

To create {+fts+} indexes, see:

- The `db.collection.createSearchIndex()` ``mongosh`` method

- The `createSearchIndexes` database command
