.. _views-landing-page:

# Views

A MongoDB view is a read-only queryable object whose contents are
defined by an `aggregation pipeline` on
other collections or views.

MongoDB does not persist the view contents to disk. A view's content is
computed on-demand when a client queries the view.

> **Note:** Disambiguation

   This page discusses standard views. For discussion of on-demand
   materialized views, see `manual-materialized-views`.

   To understand the differences between the view types, see
   `view-materialized-view-compare`.

.. |page-topic| replace:: `create materialized views in the UI`

## Use Cases

You can use views to:

- Create a view on a collection of employee data to exclude any
  personally identifiable information (PII).

- Create a view on a collection of sensor data to add computed
  fields and metrics.

- Create a view that joins two collections containing inventory and
  order history. Your application can query the view without managing or
  understanding the underlying pipeline.

- Create a {+fts+} or {+avs+} index on a view to partially
  index a collection, support incompatible data types or data
  models, and more. To learn more, see
  `fts-transform-documents-collections` and
  `avs-transform-documents-collections`.

## Create and Manage Views

To learn how to create and manage views, see the following resources:

- `atlas-ui-views`
- `manual-views-create`
- `manual-views-lookup`
- `manual-views-collation`
- `manual-views-modify`
- `manual-views-remove`

.. _view-materialized-view-compare:

## Comparison with On-Demand Materialized Views

MongoDB provides two different view types: **standard views** and
**on-demand materialized views**. Both view types return the results
from an aggregation pipeline.

- Standard views are computed when you read the view, and are not stored
  to disk.

- On-demand materialized views are stored on and read from disk. They
  use a `$merge` or `$out` stage to update the saved
  data. 

  .. note:: 

     When using `$merge`, you can use :ref:`change streams
     <changeStreams>` to watch for changes on the materialized view.
     When using `$out`, you can't watch for changes on the
     materialized view. 

### Indexes

Standard views use the indexes of the underlying collection. As a
result, you cannot create, drop or re-build general indexes on a standard view
directly, nor get a list of general indexes on the view. 

MongoDB stores search indexes and vector search indexes on disk. Accordingly,
you can create :atlas:`{+fts+} indexes
</atlas-search/transform-documents-collections/>` and :atlas:`{+avs+}
indexes </atlas-vector-search/transform-documents-collections/>` on compatible
views that contain only the following stages:

- `$addFields`
- `$set`
- `$match` wrapping an `$expr` operation

You can also create indexes directly on on-demand materialized views because
MongoDB stores those indexes on disk. 

### Performance

On-demand materialized views provide better read performance than
standard views because they are read from disk instead of computed as
part of the query. This performance benefit increases based on the
complexity of the pipeline and size of the data being aggregated.

.. _manual-views-behavior:

## Behavior

### Read Only

Views are read-only. Write operations on views return an error.

### Snapshot Isolation

Views do not maintain timestamps of collection changes and do not
support point-in-time or snapshot read isolation.

.. _views-pipelines:

### View Pipelines

The view's underlying aggregation pipeline is subject to the 100
megabyte memory limit for blocking sort and blocking group
operations. 

Pipeline stages that require more than 100 megabytes of memory to execute write 
temporary files to disk by default. These temporary files last for the duration 
of the pipeline execution and can influence storage space on your instance.

Individual ``find`` and ``aggregate`` commands can override the 
:parameter:`allowDiskUseByDefault` parameter by either:

- Using ``{ allowDiskUse: true }`` to allow writing temporary files out 
  to disk when ``allowDiskUseByDefault`` is set to ``false``

- Using ``{ allowDiskUse: false }`` to prohibit writing temporary files
  out to disk when ``allowDiskUseByDefault`` is set to ``true``

> **Note:** 

   .. include:: /includes/fact-atlas-enable-autoscaling.rst

## Access Control

.. toctree::
   :titlesonly:

   Create & Query </core/views/create-view>
   Join Collections </core/views/join-collections-with-view>
   Use Default Collation </core/views/specify-collation>
   Modify or Remove </core/views/update-view>
   Supported Operations </core/views/supported-operations>
