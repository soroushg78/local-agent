================================

# db.createView() (mongosh method)

   
.. method:: db.createView()

   .. include:: /includes/views/disambiguate-standard-materialized.rst

   Creates a `view` as the result of applying
   the specified `aggregation pipeline` to
   the source collection or view. Views act as read-only collections,
   and are computed on demand during read operations. You must create
   views in the same database as the source collection. MongoDB
   executes read operations on views as part of the underlying
   aggregation pipeline.

   .. include:: /includes/extracts/views-restriction-output-to-disk.rst

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

``db.createView`` has the following syntax:

```javascript
db.createView(<view>, <source>, <pipeline>, <collation>)
```

The method has the following parameters:

       

   * - ``source``

     - string

     - The name of the source collection or view from which to create
       the view. The name does not include the database name and implies
       the same database as the view to create; it is not the full
       namespace of the collection or view. You must create views in the
       same database as the source collection.
       
       

   * - ``pipeline``

     - array

     - An array that consists of the :ref:`aggregation pipeline stage(s)
       <aggregation-pipeline>`.  `db.createView` creates the view by
       applying the specified ``pipeline`` to the ``source`` collection or view.
       
       .. include:: /includes/extracts/views-restriction-output-to-disk.rst
               
       .. include:: /includes/extracts/views-public-definition.rst

   * - ``collation``

     - document

     - Optional. Specifies the default `collation` for the view.
       
       .. include:: /includes/extracts/collation-description.rst
       
       If the underlying ``source`` is a collection, the view does not
       inherit the collection's collation settings. 
       
       If no collation is specified, the view's default collation is the
       "simple" binary comparison collator.
       
       If the underlying ``source`` is another view, the view must specify
       the same collation settings.
       
       .. include:: /includes/extracts/collation-option-specification.rst

The ``db.createView()`` method wraps the following
`create` command operation:

```javascript
db.runCommand( { create: <view>, viewOn: <source>, pipeline: <pipeline>, collation: <collation> } )
```

> **Note:** View Names are Included in Collection List Output
   
   Operations that list collections, such as
   `db.getCollectionInfos()` and `db.getCollectionNames()`,
   include views in their outputs.

   .. include:: /includes/extracts/views-public-definition.rst

## Examples

To see examples of creating a view, see the following pages:

- `manual-views-create`
- `manual-views-lookup`
- `manual-views-collation`

## Behavior

To see behavioral details of views, see `manual-views-behavior`.
