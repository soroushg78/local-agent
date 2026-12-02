.. _schema-pattern-group-data:

# Group Data

If your schema contains a large series of data, grouping that data into
multiple smaller series can improve performance.

Your schema may also need to handle outliers in a series that cause poor
performance for more common data values. To improve performance and
organization for groups of data, you can use the :ref:`bucket
<group-data-bucket-pattern>` and :ref:`outlier
<group-data-outlier-pattern>` patterns.

## Use Cases

> **Note:** 

   `Time series collections` apply
   the bucket pattern automatically, and are suitable for most use cases
   of the bucket pattern.

## Get Started

To learn how to apply design patterns to group data, see these pages:

- `group-data-bucket-pattern`

- `group-data-outlier-pattern`

## Learn More

- `data-modeling-schema-design`

- `schema-design-patterns`

- `timeseries-create-query-procedures`

.. toctree::
   :titlesonly: 
   :hidden: 

   Bucket Pattern </data-modeling/design-patterns/group-data/bucket-pattern>
   Outlier Pattern </data-modeling/design-patterns/group-data/outlier-pattern>
   Attribute Pattern </data-modeling/design-patterns/group-data/attribute-pattern>
   Subset Pattern </data-modeling/design-patterns/group-data/subset-pattern>
