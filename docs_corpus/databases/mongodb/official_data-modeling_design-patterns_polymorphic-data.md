.. _polymorphic-data:

# Polymorphic Data

MongoDB uses a flexible data model, which means documents in a single
collection do not need to have the same structure. Polymorphic data is
data in a single collection that varies in document fields or data
types.

Generally, documents in a collection are similar in structure but may
contain slight variations depending on the application. To group
similar, non-identical documents in a single collection you can use the
`Polymorphic` and the
`Inheritance` schema design patterns.

These schema designs can improve performance by storing data based on
query access patterns, rather than storing data strictly based on
document shape.

## Use Cases

## Get Started

- `polymorphic-schema-pattern`

- `inheritance-schema-pattern`

## Learn More

- `data-modeling-schema-design`

- `schema-design-patterns`

.. toctree::
   :titlesonly: 
   :hidden: 

   Polymorphic Pattern </data-modeling/design-patterns/polymorphic-data/polymorphic-schema-pattern>
   Inheritance Pattern </data-modeling/design-patterns/polymorphic-data/inheritance-schema-pattern>
