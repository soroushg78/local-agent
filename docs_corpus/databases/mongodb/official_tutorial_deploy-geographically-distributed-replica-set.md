.. _server-replica-set-deploy-geo:

# Deploy a Geographically Redundant Self-Managed Replica Set

## Overview

This tutorial outlines the process for deploying a :term:`replica set`
with :ref:`members in multiple locations
<replica-set-geographical-distribution>`. The tutorial addresses
three-member replica sets and five-member replica sets. If you have an
even number of replica set members, add another data bearing member, if
possible, to deploy an odd number of voting members.
[#arbiter-alternative]_

For more information on distributed replica sets, see
`replica-set-geographical-distribution`. See also
`replica-set-architecture` and see `replication-toc`.

.. [#arbiter-alternative]

   If circumstances prohibit another data bearing member and you have
   an even number of voting members, you can add an arbiter instead.
   For considerations when using an arbiter, see
   `replica-set-arbiter-configuration`.

## Considerations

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

### Distribution of the Members

If possible, use an odd number of data centers, and choose a
distribution of members that maximizes the likelihood that even with a
loss of a data center, the remaining replica set members can form a
majority or at minimum, provide a copy of your data.

### Voting Members

Never deploy more than seven voting members.

## Prerequisites

For all configurations in this tutorial, deploy each replica set member
on a separate system. Although you may deploy more than one replica set member on a
single system, doing so reduces the redundancy and capacity
of the replica set. Such deployments are typically for testing
purposes.

This tutorial assumes you have installed MongoDB on each system that
will be part of your replica set. If you have not already installed
MongoDB, see the `installation tutorials`.

## Procedures

.. _replica-set-deploy-distributed-three-member:

### Deploy a Geographically Redundant Three-Member Replica Set

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

For a geographically redundant three-member replica set deployment, you
must decide how to distribute your system. Some possible distributions
for the three members are:

- Across Three Data Centers: One member to each site. 

- Across Two Data Centers: Two members to Site A and one member to Site
  B. If one of the members of the replica set is an arbiter
  [#arbiter-alternative]_, distribute the arbiter to Site A with a
  data-bearing member.
  

> **Note:** 

   For production deployments, we recommend deplying config server and shard replica
   sets on at least three data centers. This configuration provides high availability in case
   a single data center goes down.

### Deploy a Geographically Redundant Five-Member Replica Set

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

For a geographically redundant five-member replica set deployment, you
must decide how to distribute your system. Some possible distributions
for the five members are:

- Across Three Data Centers: Two members in Site A, two members in Site
  B, one member in Site C.

- Across Four Data Centers: Two members in one site, and one member in
  the other three sites.

- Across Five Data Centers: One member in each site.

- Across Two Data Centers: Three members in Site A and two members in
  Site B. If possible, avoid distributing config server replica set across only
  two data centers.

> **Note:** 

   For production deployments, we recommend deplying config server and shard replica
   sets on at least three data centers. This configuration provides high availability in case
   a single data center goes down.
