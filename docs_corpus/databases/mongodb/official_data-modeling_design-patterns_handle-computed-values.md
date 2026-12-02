.. _schema-design-computed-values:

# Handle Computed Values

If you want to return calculated data values to your application, you can 
improve performance by running computations in your database rather than when 
the data is requested. The application may require either precise calculations 
or approximate results. By using the :ref:`Computed 
<computed-schema-pattern>` and the `Approximation` 
schema patterns, you can pre-compute and store the resulting values ahead of 
time (for example on insert or with a periodic task) so they are readily available 
when you request the data.

## Use Cases

## Get Started

To learn how to apply design patterns for computed values, see these pages:

- `computed-schema-pattern`

- `approximation-schema-pattern`

## Learn More

- `data-modeling-schema-design`

- `schema-design-patterns`

.. toctree::
   :titlesonly: 
   :hidden: 

   Computed Data </data-modeling/design-patterns/computed-values/computed-schema-pattern>
   Approximation Pattern </data-modeling/design-patterns/computed-values/approximation-schema-pattern>
