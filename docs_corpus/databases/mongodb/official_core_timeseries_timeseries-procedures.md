.. _timeseries-create-query-procedures:

# Create and Query a Time Series Collection

This page shows how to create and query a time series collection. The code
examples provided create and work with sample weather data that contains
time, temperature, and sensor information.

> **Note:** Feature Compatibility Version Requirement

   You can only create time series collections on a system with
   `featureCompatibilityVersion` set to 5.0 or greater.

.. composable-tutorial::
   :options: interface, language
   :defaults: mongosh, None

   .. _manual-timeseries-collection-create:

   Create a Time Series Collection

   .. selected-content::
      :selections: driver, csharp

      .. include:: /includes/ts-create-collection-csharp.rst

   .. selected-content::
      :selections: driver, java-sync

      .. include:: /includes/ts-create-collection-java.rst

   .. selected-content::
      :selections: driver, nodejs

      .. include:: /includes/ts-create-collection-node.rst

   .. selected-content::
      :selections: driver, python

      .. include:: /includes/ts-create-collection-python.rst

   .. selected-content::
      :selections: mongosh, None

      .. include:: /includes/ts-create-collection-mongosh.rst

   .. _time-series-fields:

   .. include:: /includes/ts-field-reference.rst

   Insert Measurements into a Time Series Collection

   .. selected-content::
      :selections: driver, csharp

      .. include:: /includes/ts-insert-measurements-csharp.rst

   .. selected-content::
      :selections: driver, java-sync

      .. include:: /includes/ts-insert-measurements-java.rst

   .. selected-content::
      :selections: driver, nodejs

      .. include:: /includes/ts-insert-measurements-node.rst

   .. selected-content::
      :selections: driver, python

      .. include:: /includes/ts-insert-measurements-python.rst

   .. selected-content::
      :selections: mongosh, None

      .. include:: /includes/ts-insert-measurements-mongosh.rst

   .. _timeseries-query-example:

   Query a Time Series Collection

   .. selected-content::
      :selections: driver, csharp

      .. include:: /includes/ts-query-collection-csharp.rst

   .. selected-content::
      :selections: driver, java-sync

      .. include:: /includes/ts-query-collection-java.rst

   .. selected-content::
      :selections: driver, nodejs

      .. include:: /includes/ts-query-collection-node.rst

   .. selected-content::
      :selections: driver, python

      .. include:: /includes/ts-query-collection-python.rst

   .. selected-content::
      :selections: mongosh, None

      .. include:: /includes/ts-query-collection-mongosh.rst

   Run Aggregations on a Time Series Collection

   .. selected-content::
      :selections: driver, csharp

      .. include:: /includes/ts-run-aggregations-csharp.rst

   .. selected-content::
      :selections: driver, java-sync

      .. include:: /includes/ts-run-aggregations-java.rst

   .. selected-content::
      :selections: driver, nodejs

      .. include:: /includes/ts-run-aggregations-node.rst

   .. selected-content::
      :selections: driver, python

      .. include:: /includes/ts-run-aggregations-python.rst

   .. selected-content::
      :selections: mongosh, None

      .. include:: /includes/ts-run-aggregations-mongosh.rst
