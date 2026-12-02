=========================================================

# Configure MongoDB with Kerberos Authentication on Windows

## Overview

MongoDB Enterprise supports authentication using a :doc:`Kerberos
service </core/kerberos>`. Kerberos is an industry standard
authentication protocol for large client/server systems. Kerberos allows
MongoDB and applications to take advantage of existing authentication
infrastructure and processes. MongoDB Enterprise only supports the
`MIT implementation <https://kerberos.org/>`__
of Kerberos.

## Prerequisites

Setting up and configuring a Kerberos deployment is beyond the scope of
this document. This tutorial assumes have configured a :ref:`Kerberos
service principal <kerberos-service-principal>` for each
`mongod.exe` and `mongos.exe` instance.

For replica sets and sharded clusters, ensure that your configuration
uses fully qualified domain names (FQDN) rather than IP addresses or
unqualified hostnames. You must use the FQDN for GSSAPI to correctly
resolve the Kerberos realms and allow you to connect.

## Procedures

## Additional Considerations

### Configure ``mongos.exe`` for Kerberos

To start `mongos.exe` with Kerberos support, set the
`mongos.exe` parameter :parameter:`authenticationMechanisms`
to ``GSSAPI``. You must start `mongos.exe` as the
`service principal account`:

```bash
mongos.exe --setParameter authenticationMechanisms=GSSAPI <additional mongos options>
```

For example, the following starts a `~bin.mongos` instance with
Kerberos support:

```bash
mongos.exe --setParameter authenticationMechanisms=GSSAPI --configdb shard0.example.net, shard1.example.net,shard2.example.net --keyFile C:\<path>\mongos.keyfile --bind_ip localhost,<hostname(s)|ip address(es)>
```

Modify or include any additional `mongos.exe` options as required
for your configuration. For example, instead of using
:option:`--keyFile <mongos --keyFile>` for internal authentication of sharded cluster
members, you can use :ref:`X.509 member authentication
<x509-internal-authentication>` instead.

.. _assign-service-principal-name:

### Assign Service Principal Name to MongoDB Windows Service

Use ``setspn.exe`` to assign the service principal name (SPN) to the
account running the `mongod.exe` and the
`mongos.exe` service:

```bash
setspn.exe -S <service>/<fully qualified domain name> <service account name>
```

.. example::

  If `mongod.exe` runs as a service named
  ``mongodb`` on ``testserver.mongodb.com`` with the service account
  name ``mongodtest``, assign the SPN as follows:

  .. code-block:: bash

     setspn.exe -S mongodb/testserver.mongodb.com mongodtest

.. _enable-mixed-kerberos-and-cr-windows:

### Incorporate Additional Authentication Mechanisms

Kerberos authentication (`GSSAPI` (Kerberos))
can work alongside:

- MongoDB's SCRAM authentication mechanism:

  - `SCRAM-SHA-1` 

  - `SCRAM-SHA-256` 
  
- MongoDB's authentication mechanism for LDAP:

  - `PLAIN` (LDAP SASL)
 
- MongoDB's authentication mechanism for X.509:

  - `MONGODB-X509`)

Specify the mechanisms as follows:

```bash
--setParameter authenticationMechanisms=GSSAPI,SCRAM-SHA-256
```

Only add the other mechanisms if in use. This parameter setting does
not affect MongoDB's internal authentication of cluster members.

## Testing and Verification

After completing the configuration steps, you can validate your
configuration with the `~bin.mongokerberos` tool.

`~bin.mongokerberos` provides a convenient method to verify your 
platform's Kerberos configuration for use with MongoDB, and to test that 
Kerberos authentication from a MongoDB client works as expected. See the 
`~bin.mongokerberos` documentation for more information.

`~bin.mongokerberos` is available in MongoDB Enterprise only.
