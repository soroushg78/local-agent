=====================================================

# Configure Kerberos and Active Directory Authorization

`MongoDB Enterprise
<http://www.mongodb.com/products/mongodb-enterprise-advanced>`_ supports
querying an LDAP server for the LDAP groups to which an authenticated user
belongs. MongoDB maps the LDAP distinguished names (DN) of each returned
group to `roles` on the ``admin`` database. MongoDB authorizes
the user based on the mapped roles and their associated privileges. See
`LDAP Authorization` for more information.

MongoDB Enterprise supports authentication using a :doc:`Kerberos service
</core/kerberos>`. Kerberos is an industry standard authentication protocol
for large client/server systems.

This tutorial describes how to configuring MongoDB to perform authentication
through a Kerberos server and authorization through an Active Directory (AD)
server via the platform libraries.

## Prerequisites

> **Note:** 

   Thoroughly familiarize yourself with the following subjects before
   proceeding:

   - `Kerberos Authentication`
   - `LDAP Authorization`
   - `Active Directory <https://msdn.microsoft.com/en-us/library/bb742424.aspx>`_

A full description of :abbr:`AD (Active Directory)` is beyond the scope of
this tutorial. This tutorial assumes prior knowledge of :abbr:`AD (Active
Directory)`.

MongoDB supports using SASL mechanisms for binding between the MongoDB server
and :abbr:`AD (Active Directory)`. A full description of SASL, SASL
mechanisms, or the specific :abbr:`AD (Active Directory)` configuration
requirements for a given SASL mechanism are beyond the scope of this tutorial.
This tutorial assumes prior knowledge of SASL and its related subject matter.

Setting up and configuring a Kerberos deployment is beyond the scope of
this document. This tutorial assumes you have configured a
`Kerberos service principal` for each
`~bin.mongod` and `~bin.mongos` instance in your MongoDB
deployment, and you have a valid `keytab file` for
for each `~bin.mongod` and `~bin.mongos` instance.

For replica sets and sharded clusters, ensure that your configuration
uses fully qualified domain names (FQDN) rather than IP addresses or
unqualified hostnames. You must use the FQDN for GSSAPI to correctly
resolve the Kerberos realms and allow you to connect.

To verify that you are using MongoDB Enterprise, pass the ``--version``
command line option to the `~bin.mongod` or `~bin.mongos`:

```bash
mongod --version
```

In the output from this command, look for the string ``modules:
subscription`` or ``modules: enterprise`` to confirm you are using the
MongoDB Enterprise binaries.

## Considerations

This tutorial explains configuring MongoDB for Kerberos authentication and
:abbr:`AD (Active Directory)` authorization.

To perform this procedure on your own MongoDB server, you must modify the
given procedures with respect to your own specific infrastructure, especially
Kerberos configurations, constructing :abbr:`AD (Active Directory)` queries,
or managing users.

### Transport Layer Security

By default, MongoDB creates a TLS/SSL connection when binding to the :abbr:`AD
(Active Directory)` server. This requires configuring the host of the MongoDB
server to have access to the AD server's Certificate Authority (CA)
certificates.

This tutorial provides instructions for the required host configurations.

This tutorial assumes you have access to the AD server's CA certificates and
can create a copy of the certificates on the MongoDB server.

.. _kerb-auth-ldap-authz-adschema:

### Example Active Directory Schema

This tutorial uses the following example :abbr:`AD (Active Directory)` objects
as the basis for the provided queries, configurations, and output. Each object
shows only a subset of the possible attributes.

.. _kerb-auth-ldap-authz-userObj:

User Objects
++++++++++++

```bash
dn:CN=bob,CN=Users,DC=marketing,DC=example,DC=com
userPrincipalName: bob@marketing.example.com
memberOf: CN=marketing,CN=Users,DC=example,DC=com

dn:CN=alice,CN=Users,DC=engineering,DC=example,DC=com
userPrincipalName: alice@engineering.example.com
memberOf: CN=web,CN=Users,DC=example,DC=com
memberOf: CN=PrimaryApplication,CN=Users,DC=example,DC=com

dn:CN=sam,CN=Users,DC=dba,DC=example,DC=com
userPrincipalName: sam@dba.example.com
memberOf: CN=dba,CN=Users,DC=example,DC=com
memberOf: CN=PrimaryApplication,CN=Users,DC=example,DC=com

dn:CN=joe,CN=Users,DC=analytics,DC=example,DC=com
userPrincipalName: joe@analytics.example.com
memberof: CN=marketing,CN=Users,DC=example,DC=com
```

.. _kerb-auth-ldap-authz-groupObj:

Group Objects
+++++++++++++

```bash
dn:CN=marketing,CN=Users,DC=example,DC=com
member:CN=bob,CN=Users,DC=marketing,DC=example,DC=com
member:CN=joe,CN=Users,DC=analytics,DC=example,DC=com

dn:CN=engineering,CN=Users,DC=example,DC=com
member:CN=web,CN=Users,DC=example,DC=com
member:CN=dba,CN=users,DC=example,DC=com

dn:CN=web,CN=Users,DC=example,DC=com
member:CN=alice,CN=Users,DC=engineering,DC=example,DC=com

dn:CN=dba,CN=Users,DC=example,DC=com
member:CN=sam,CN=Users,DC=dba,DC=example,DC=com

dn:CN=PrimaryApplication,CN=Users,DC=example,DC=com
member:CN=sam,CN=Users,DC=dba,DC=example,DC=com
member:CN=alice,CN=Users,DC=engineering,DC=example,DC=com
```

### Active Directory Credentials

This tutorial uses a username and password for performing queries on the
:abbr:`AD (Active Directory)` server. The credentials provided must have
sufficient privileges on the AD server for supporting queries related to
:setting:`security.ldap.userToDNMapping` or
:setting:`security.ldap.authz.queryTemplate`.

### Replica Sets

MongoDB LDAP authorization requires *every* `~bin.mongod` in the replica
set to be on at least MongoDB 3.4.0 or later.

### Sharded Clusters

MongoDB LDAP authorization requires *every* `~bin.mongod` and
`~bin.mongos` in the sharded cluster to be on at least MongoDB 3.4.0 or
later.

## Procedure

This procedure produces the following configuration file:

```yaml
security:
   authorization: "enabled"
   ldap:
      servers: activedirectory.example.net"
      bind:
         queryUser: "mongodbadmin@dba.example.com"
         queryPassword: "secret123"
      userToDNMapping:
         '[
            {
               match: "(.+)"
               ldapQuery: "DC=example,DC=com??sub?(userPrincipalName={0})"
            }
         ]'
      authz:
         queryTemplate: "DC=example,DC=com??sub?(&(objectClass=group)(member:1.2.840.113556.1.4.1941:={USER}))"
setParameter:
   authenticationMechanisms: "GSSAPI"
```

> **Note:** 

   The given sample configuration requires modification to match your :abbr:`AD
   (Active Directory)` schema, directory structure, and configuration. You may
   also require additional :doc:`configuration file options
   </reference/configuration-options>` for your deployment.

For more information on configuring roles and privileges, see:

- `role-based access control`

- `privilege actions`

- `collection level access control`

## Testing and Verification

After completing the configuration steps, you can validate your
configuration with the `~bin.mongokerberos` tool.

`~bin.mongokerberos` provides a convenient method to verify your 
platform's Kerberos configuration for use with MongoDB, and to test that 
Kerberos authentication from a MongoDB client works as expected. See the 
`~bin.mongokerberos` documentation for more information.

`~bin.mongokerberos` is available in MongoDB Enterprise only.
