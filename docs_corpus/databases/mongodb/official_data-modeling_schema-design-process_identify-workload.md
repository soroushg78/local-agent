.. _data-modeling-identify-workload:

# Identify Application Workload

.. dismissible-skills-card::
   :skill: Schema Design Patterns & Antipatterns
   :url: https://learn.mongodb.com/skills?openTab=data%20modeling

The first step in the :ref:`schema design process
<data-modeling-schema-design>` is to identify the operations that your
application runs most frequently. This helps you create effective 
indexes and minimize the number of calls the application makes to the database.

Consider the scenarios your application currently supports and scenarios 
it may support in the future.

## Steps

.. procedure::
   :style: normal

   .. step:: Identify the data your application needs

      To identify the data that your application needs, consider the
      following factors:

      - Your application's users and the information they need.
      - Your business domain.
      - Application logs and frequently-run queries. To see database
        commands run on a MongoDB deployment, see
        `database-profiler`.

   .. step:: Create a workload table with your application's queries

      Fill out the following table with the queries that your
      application needs to run:

      .. list-table::
         :header-rows: 1
         :widths: 10 10 10 10 10

         * - Action
           - Query Type
           - Information
           - Frequency
           - Priority

         * - The action that a user takes to trigger the query.
         
           - The type of query (read or write).

           - The document fields that are either written or returned by
             the query.

           - How frequently your application runs the query.
           
             Queries that are run frequently benefit from indexes and
             should be optimized to avoid lookup operations.

           - How critical the query is to your application.

## Example

The following example shows a workload table for a blog application:

## Next Steps

After you identify your application's workload, the next step in the
schema design process is to map related data in your schema. See
`data-modeling-map-relationships`.
