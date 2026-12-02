.. _server-diagnose-queries:

# Analyze Query Performance

.. |both| replace:: Atlas clusters and self-hosted deployments
.. |m10-atlas| replace:: M10+ Atlas clusters

MongoDB provides several ways to examine the performance of your
workload, allowing you to understand query performance and identify
long-running queries. Understanding query performance helps you build
effective indexes and ensure your application runs critical queries
efficiently.

## Identify Slow Queries

Use the following methods to identify slow queries that occur on your
deployment.

### Performance Overview

The following methods provide overviews of your deployment's
performance. Use these methods to determine if there are performance
issues that need to be addressed:

### Analyze a Slow Query

Use these methods to analyze a slow query and determine the cause of
poor performance:

## Perform Advanced Query Analysis

The following methods are suited for deeper investigation of problematic
queries, and can provide fine-grained performance insights:

.. toctree::
   :titlesonly:

   Explain Results </reference/explain-results>
   Database Profiler </tutorial/manage-the-database-profiler>
   Monitor Slow Queries </tutorial/monitor-slow-queries>
   Block Slow Queries </tutorial/operation-rejection-filters>
   Troubleshoot Slow Queries in Production </troubleshooting/slow-queries-in-production>
