.. _schema-design-antipatterns:

# Schema Design Anti-Patterns

Schema design anti-patterns are inefficient ways to structure your database 
schema. They can create unnecessary complexity and cause performance issues. 
Recognizing and avoiding schema design anti-patterns can help create 
applications with better performance. 

## Get Started

To learn more about schema design anti-patterns, see the following pages:

## Details

The `MongoDB Atlas Performance Advisor` (available for 
M10 clusters or higher) and :compass:`MongoDB Compass Performance Insights 
</manage-data/performance-insights>` identify schema design anti-patterns in your 
database. It is important to understand the Atlas anti-pattern warnings in order to 
properly correct the issues and prevent the use of anti-patterns. 

.. _schema-design-performance-advisor:

## View Schema Suggestions in Performance Advisor

.. procedure::
   :style: normal
      
   .. include:: /includes/data-modeling/steps-db-deployments-page.rst

   .. step:: Click the replica set where the collection resides.

      If the replica set is part of a sharded cluster, first click the
      sharded cluster containing the replica set.
      
   .. step:: Click :guilabel:`Performance Advisor`.
      
   .. step:: View recommendations.

      In the :guilabel:`Performance Advisor` tab, click 
      :guilabel:`Explore Recommendations` on the 
      :guilabel:`Improve Schema` card.

   .. step:: (Optional) Change which host results to view.

      By default, the results correspond to one of the primary hosts. 
      However, you can select another host from the drop-down.

## Learn More

For recommended schema design patterns, see the following: `schema-design-patterns` and 
`data-modeling-apply-patterns`.

.. toctree::
   :titlesonly: 
   :hidden: 

   /data-modeling/design-antipatterns/unbounded-arrays
   /data-modeling/design-antipatterns/reduce-collections
   /data-modeling/design-antipatterns/unnecessary-indexes
   /data-modeling/design-antipatterns/bloated-documents
   /data-modeling/design-antipatterns/reduce-lookup-operations
