.. _server-replica-set-deploy:

# Deploy a Self-Managed Replica Set

## Overview

Three member :term:`replica sets <replica set>` provide enough
redundancy to survive most network partitions and other system
failures. These sets also have sufficient capacity for many distributed
read operations. Replica sets should always have an odd number of
members. This ensures that :doc:`elections
</core/replica-set-elections>` will proceed smoothly. For more about
designing replica sets, see :doc:`the Replication overview
</replication>`.

.. |page-topic| replace:: how to deploy a replica set
.. |link-topic-ing| replace:: deploying a replica set
.. |atlas-url| replace:: :atlas:`Create a Cluster </tutorial/create-new-cluster>`

This page covers |page-topic| for :term:`self-managed` 
deployments.

To learn more about |link-topic-ing| for deployments hosted in MongoDB
Atlas, see |atlas-url|.

## Requirements

For production deployments, host each `~bin.mongod` instance on
a separate machine serviced by redundant power circuits and redundant
network paths. This includes instances running on virtual machines.

Before you can deploy a replica set, you must install MongoDB on
each system that will be part of your :term:`replica set`.
If you have not already installed MongoDB, see the `installation tutorials`.

.. _considerations-when-deploying-rs:

## Considerations When Deploying a Replica Set

### Architecture

In production, deploy each member of the replica set to its own machine.
If possible, ensure that MongoDB listens on the default port of 
``27017``.

> **Note:** 

   Outside of a rolling upgrade, all `~bin.mongod` members of 
   a :term:`replica set` should use the same major version of 
   MongoDB.

For more information, see `/core/replica-set-architectures`.

### Hostnames

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

### IP Binding

Use the :option:`--bind_ip <mongod --bind_ip>` option to ensure that
MongoDB listens for connections from applications on configured
addresses.

> **Note:** 

   Before you bind your instance to a publicly-accessible IP address,
   you must secure your cluster from unauthorized access. For a complete
   list of security recommendations, see
   `security-checklist`. At minimum, consider
   `enabling authentication` and :ref:`hardening
   network infrastructure <network-config-hardening>`.

MongoDB binaries, `~bin.mongod` and `~bin.mongos`, bind
to localhost by default. If the :setting:`net.ipv6` configuration file
setting or the ``--ipv6`` command line option is set for the binary,
the binary additionally binds to the localhost IPv6 address.

By default `~bin.mongod` and `~bin.mongos` that are
bound to localhost only accept connections from clients that are
running on the same computer. This binding behavior includes
`~bin.mongosh` and other members of your replica set or sharded
cluster. Remote clients cannot connect to binaries that are bound only
to localhost.

To override the default binding and bind to other IP addresses, use the
:setting:`net.bindIp` configuration file setting or the ``--bind_ip``
command-line option to specify a list of hostnames or IP addresses.

> **Note:** 

   Starting in MongDB 5.0, `split horizon DNS 
   <https://en.wikipedia.org/wiki/Split-horizon_DNS>`__ nodes that are
   only configured with an IP address fail startup validation and
   report an error. See :parameter:`disableSplitHorizonIPCheck`.

For example, the following `~bin.mongod` instance binds to both
the localhost and the hostname ``My-Example-Associated-Hostname``, which is
associated with the IP address ``198.51.100.1``:

```none
mongod --bind_ip localhost,My-Example-Associated-Hostname
```

In order to connect to this instance, remote clients must specify
the hostname  or its associated IP address ``198.51.100.1``:

```none
mongosh --host My-Example-Associated-Hostname

mongosh --host 198.51.100.1
```

### Connectivity

Ensure that network traffic can pass securely between all members of the set and
all clients in the network .

Consider the following:

- Establish a virtual private network. Ensure that your network topology
  routes all traffic between members within a single site over the local
  area network.

- Configure access control to prevent connections from unknown clients
  to the replica set.

- Configure networking and firewall rules so that incoming and outgoing
  packets are permitted only on the default MongoDB port and only from
  within your deployment. See the IP Binding considerations.

Ensure that each member of a replica set is accessible by
way of resolvable DNS or hostnames. You should either configure your
DNS names appropriately or set up your systems' ``/etc/hosts`` file to
reflect this configuration.

Each member must be able to connect to every other member. For
instructions on how to check your connection, see
`replica-set-troubleshooting-check-connection`.

### Configuration

Create the directory where MongoDB stores data files before deploying
MongoDB.

Specify the `~bin.mongod` configuration in a :doc:`configuration
file </reference/configuration-options>` stored in ``/etc/mongod.conf``
or a related location.

For more information about configuration options, see
`/reference/configuration-options`.

## Deploy a Replica Set in the Terminal

Use the following steps to create a three-member
:term:`replica set` from three existing `~bin.mongod` instances
running with `access control` disabled.

To deploy a replica set with enabled `access control`, see
`deploy-repl-set-with-auth`. If you want to deploy a
replica set from a single MongoDB instance, see
`server-replica-set-deploy-convert`. For more
information on replica set deployments, see the `replication` and
`replica-set-architecture` documentation.

.. seealso::

   `deploy-repl-set-with-auth`
