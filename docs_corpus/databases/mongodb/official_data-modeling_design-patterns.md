.. _schema-design-patterns:
.. _data-modeling-patterns:

# Schema Design Patterns

.. dismissible-skills-card::
   :skill: Schema Design Patterns & Antipatterns
   :url: https://learn.mongodb.com/skills?openTab=data%20modeling

Use schema design patterns to optimize your data model based on how your
application queries and uses data.

`schema-design-computed-values`
  Perform calculations in the database so results are ready when the
  client requests data.

`schema-pattern-group-data`
   Group data into series to improve performance and account for
   outliers.

`polymorphic-data`
   Handle variable document fields and data types in a single
   collection.

`schema-pattern-migrations`
   Prepare for schema changes to account for changing technical
   requirements.

`archive-data-pattern`
   Move old data to a separate location to increase storage and improve
   performance where data is accessed most frequently.

`data-modeling-single-collection-pattern`
   Use references to group related documents of different types into a
   single collection.

.. toctree::
   :titlesonly: 
   :hidden: 

   Computed Values </data-modeling/design-patterns/handle-computed-values>
   Group Data </data-modeling/design-patterns/group-data>
   Polymorphic Data </data-modeling/design-patterns/polymorphic-data>
   Versioning </data-modeling/design-patterns/data-versioning>
   Archive Data </data-modeling/design-patterns/archive>
   Single Collection </data-modeling/design-patterns/single-collection>
