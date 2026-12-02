.. _sharding-shards:
.. _sharding-production-architecture:

# Sharded Cluster Components

A MongoDB :term:`sharded cluster` consists of the following components:

- `shard`: Each shard contains a
  subset of the sharded data. Each shard must be deployed as a :term:`replica
  set`.

- `/core/sharded-cluster-query-router`: The ``mongos`` acts as a
  query router, providing an interface between client applications and the
  sharded cluster.

- `config servers`: Config
  servers store metadata and configuration settings for the cluster.
  Config servers must be deployed as a replica set (CSRS). Starting in
  MongoDB 8.0, you can deploy the config server as a
  `config shard` that also stores
  application data.

.. _sc-production-configuration:

## Production Configuration

In a production cluster, ensure that data is redundant and
that your systems are highly available. Consider the following
for a production sharded cluster deployment:

- Deploy Config Servers as a 3 member :term:`replica set`
- Deploy each Shard as a 3 member :term:`replica set`
- Deploy one or more `~bin.mongos` routers

### Replica Set Distribution

For production deployments, we recommend deploying config server and shard replica
sets on at least three data centers. This configuration provides high availability in case
a single data center goes down.

### Number of Shards

Sharding requires at least two shards to distribute sharded data. Single
shard sharded clusters may be useful if you plan on enabling sharding in
the  near future, but do not need to at the time of deployment.

.. _sharded-cluster-components-distribution:

### Number of ``mongos`` and Distribution

`~bin.mongos` routers support high availability and scalability
when deploying multiple ``mongos`` instances. If a proxy or load 
balancer is between the application and the ``mongos`` routers, you 
must configure it for :term:`client affinity`. Client affinity allows 
every connection from a single client to reach the same ``mongos``. 
For shard-level high availability, either:

- Add ``mongos`` instances on the same hardware where ``mongod`` 
  instances are already running. 
- Embed ``mongos`` routers on the same hardware where the application is hosted. 

`~bin.mongos` routers communicate frequently with your config 
servers. As you increase the number of routers, performance may degrade. 
If performance degrades, reduce the number of routers.

The following diagram shows a common sharded cluster architecture used
in production:

### Config Shards

.. versionadded:: 8.0

Starting in MongoDB 8.0, you can deploy the config server as a
`config shard` that stores application data
in addition to cluster metadata. A config shard requires fewer nodes
than a dedicated config server deployment. For more information, see
`Config Shards`.

The following diagram shows a sharded cluster architecture that uses an
embedded config shard:

## Development Configuration

For testing and development, you can deploy a sharded cluster with a
minimum number of components. These **non-production** clusters have the
following components:

- One `~bin.mongos` instance.

- A single shard :term:`replica set`.

- A replica set `config server`.

The following diagram shows a sharded cluster architecture used for
**development only**:

Starting in MongoDB 8.0, you can deploy a config shard for testing and
development. This **non-production** cluster has the
following components:

- One `~bin.mongos` instance.

- A single `config shard`.

> **Note:** Use the test cluster architecture for testing and
   development only.

.. seealso::

   `/tutorial/deploy-shard-cluster/`

.. toctree::
   :titlesonly: 
   :hidden: 

   Shards </core/sharded-cluster-shards>
   Config Servers (metadata) </core/sharded-cluster-config-servers>
   Router (mongos) </core/sharded-cluster-query-router>
