.. _security-ldap:

# Self-Managed LDAP Proxy Authentication

`MongoDB Enterprise
<http://www.mongodb.com/products/mongodb-enterprise-advanced>`_ supports
proxying authentication requests to a Lightweight Directory Access Protocol
(LDAP) service.

MongoDB supports simple and SASL binding to LDAP servers:

## Considerations

A full description of LDAP is beyond the scope of this documentation. This
page assumes prior knowledge of LDAP.

This documentation only describes MongoDB LDAP authentication, and does not
replace other resources on LDAP. We encourage you to thoroughly familiarize
yourself with LDAP and its related subject matter before configuring LDAP
authentication.

MongoDB can provide `professional services
<https://www.mongodb.com/products/consulting>`_ for optimal
configuration of LDAP authentication for your MongoDB deployment.

.. _ldap-digest-md5-unsupported:

### DIGEST-MD5 Not Supported with Cyrus SASL 2.1.28 and Later

On hosts with Cyrus SASL 2.1.28 or later, MongoDB does not support LDAP
SASL binding with the ``DIGEST-MD5`` mechanism. If you set
:setting:`security.ldap.bind.method` to ``sasl`` and specify
``DIGEST-MD5`` in :setting:`security.ldap.bind.saslMechanisms`,
``mongod`` and ``mongos`` fail to start.

To use LDAP binding on an affected host, consider one of the following
alternatives:

- Set ``security.ldap.bind.method`` to ``sasl`` with 
  ``security.ldap.bind.saslMechanisms`` set to ``PLAIN``.
- Set ``security.ldap.bind.method`` to ``simple``.

Since these alternative options send credentials to the LDAP server in
the bind request, ensure that
:setting:`security.ldap.transportSecurity` is set to ``tls`` to keep
credentials encrypted in transit.

### Connection Pool

When connecting to the LDAP server for authentication or authorization, MongoDB
by default:

- Uses connection pooling if run:

  - on Windows or

  - on Linux where MongoDB Enterprise binaries are linked against
    `libldap_r`.

- Does not use connection pooling if run:

  - on Linux where MongoDB Enterprise binaries are linked against
    `libldap`.

To change the connection pooling behavior, update the
:parameter:`ldapUseConnectionPool` parameter.

### ``saslauthd`` and Directory Permissions

> **Note:** 

   The parent directory of the ``saslauthd`` Unix domain socket file
   specified to :setting:`security.sasl.saslauthdSocketPath` or
   :parameter:`--setParameter saslauthdPath <saslauthdPath>` must grant 
   read and execute  (``r-x``) permissions for either: 

   - The user starting the `mongod` or 
     `mongos`, *or* 
   - A group to which that user belongs.

   The `~bin.mongod` or `~bin.mongos` cannot successfully authenticate via
   ``saslauthd`` without the specified permission on the ``saslauthd`` 
   directory and its contents.

.. _libldap-vs-libldap_r:

### ``libldap`` and ``libldap_r``

### Managing LDAP Users on the MongoDB server

When using LDAP authentication **without** :ref:`LDAP authorization
<ldap-authorization>`, user management requires managing users both on
the LDAP server and the MongoDB server. For each user authenticating via
LDAP, MongoDB requires a user on the ``$external`` database whose name
exactly matches the authentication username. Changes to a user on the
LDAP server may require changes to the corresponding MongoDB
``$external`` user.

.. example::

   A user authenticates as ``sam@dba.example.com``. The MongoDB server
   binds to the LDAP server and authenticates the user, respecting any
   :setting:`username transformations <security.ldap.userToDNMapping>`.
   On successful authentication, the MongoDB server then checks the
   ``$external`` database for a user ``sam@dba.example.com`` and
   grants the authenticated user the roles and privileges associated to
   that user.

To manage users on the MongoDB server, you must authenticate as an LDAP user
whose corresponding MongoDB ``$external`` user has user administrative
privileges on the ``$external`` database, such as those provided by
:authrole:`userAdmin`.

> **Note:** 

   If no ``$external`` users have user administrative privileges on
   ``$external`` database, you cannot perform user management for LDAP
   authentication. This scenario may occur if you configure users prior to
   enabling LDAP authentication, but do not create the appropriate user
   administrators.

### Managing existing non-LDAP users

If there are existing users not on the ``$external`` database, you must meet
the following requirements for each user to ensure continued access:

- User has a corresponding user object on the LDAP server

- User exists on the ``$external`` database with equivalent roles and
  privileges

If you want to continue allowing access by users *not* on the
``$external`` database, you must configure :setting:`setParameter`
:parameter:`authenticationMechanisms` to include ``SCRAM-SHA-1`` and/or
``SCRAM-SHA-256`` as appropriate. Users must then specify
``--authenticationMechanism SCRAM-SHA-1`` or
``SCRAM-SHA-256`` when authenticating.

### Deploying LDAP authentication on a replica set

For :term:`replica sets <replica set>`, configure LDAP authentication on
:term:`secondary` and :term:`arbiter` members first before configuring the
:term:`primary`. This also applies to :ref:`shard replica sets
<shards-concepts>`, or `config server replica sets`.
Configure one replica set member at a time to maintain a majority of members
for write availability.

### Deploying LDAP authentication on a sharded cluster

In :term:`sharded clusters <sharded cluster>`, you must configure LDAP
authentication on the :term:`config servers <config server>` and each
`~bin.mongos` for cluster-level users. You can optionally configure LDAP
authorization on each :term:`shard` for shard-local users.

.. _security-ldap-connect-native:

## LDAP Authentication via the Operating System LDAP libraries

The LDAP authentication via OS libraries process is summarized below:

#. A client authenticates to MongoDB, providing a user's credentials.

#. If the username requires mapping to an LDAP DN prior to binding against the
   LDAP server, MongoDB can apply transformations based on the configured
   :setting:`security.ldap.userToDNMapping` setting.

#. MongoDB binds to an LDAP server specified in
   :setting:`security.ldap.servers` using the provided username or, if a
   transformation was applied, the transformed username.

   MongoDB uses simple binding by default, but can also use ``sasl`` binding
   if configured in :setting:`security.ldap.bind.method` and
   :setting:`security.ldap.bind.saslMechanisms`.

   If a transformation requires querying the LDAP server, or if the LDAP
   server disallows anonymous binds, MongoDB uses the username and password
   specified to :setting:`security.ldap.bind.queryUser` and
   :setting:`security.ldap.bind.queryPassword` to bind to the LDAP server
   before attempting to authenticate the provided user credentials.

#. The LDAP server returns the result of the bind attempt to MongoDB. On
   success, MongoDB attempts to authorize the user.

#. The MongoDB server attempts to map the username to a user on the
   ``$external`` database, assigning the user any roles or privileges
   associated to a matching user. If MongoDB cannot find a matching user,
   authentication fails.

#. The client can perform those actions for which MongoDB granted the
   authenticated user roles or privileges.

To use LDAP for authentication via operating system libraries, specify the
following settings as a part of your `~bin.mongod` or `~bin.mongos`
configuration file:

## LDAP Authentication via ``saslauthd``

> **Note:** 

   .. include:: /includes/admonition-mongodb-enterprise-windows-ldap.rst

### Considerations

- Linux MongoDB servers support binding to an LDAP server via the
  ``saslauthd`` daemon.

- Use secure encrypted or trusted connections between clients and the
  server, as well as between ``saslauthd`` and the LDAP server. The
  LDAP server uses the ``SASL PLAIN`` mechanism, sending and receiving
  data in **plain text**. You should use only a trusted channel such as
  a VPN, a connection encrypted with TLS/SSL, or a trusted wired
  network.

### Configuration

To configure the MongoDB server to bind to the LDAP server using via
``saslauthd``, start the `~bin.mongod` using either
the following command line options *or* the following configuration
file settings:

You need to create or update the ``saslauthd.conf`` file with the parameters
appropriate for your LDAP server. Documenting ``saslauthd.conf`` is out
of scope for this documentation. 

> **Note:** 

   The parent directory of the ``saslauthd`` Unix domain socket file
   specified to :setting:`security.sasl.saslauthdSocketPath` or
   :parameter:`--setParameter saslauthdPath <saslauthdPath>` must grant 
   read and execute  (``r-x``) permissions for either: 

   - The user starting the `mongod` or 
     `mongos`, *or* 
   - A group to which that user belongs.

   The `~bin.mongod` or `~bin.mongos` cannot successfully authenticate via
   ``saslauthd`` without the specified permission on the ``saslauthd`` 
   directory and its contents.

The following tutorials provide basic
information on configuring ``saslauthd.conf`` to work with two popular
LDAP services:

- `/tutorial/configure-ldap-sasl-openldap`

- `/tutorial/configure-ldap-sasl-activedirectory`

Please see the documentation for ``saslauthd`` as well as your specific
LDAP service for guidance.

## Connect to a MongoDB server via LDAP authentication

To authenticate to a MongoDB server via LDAP authentication, use
`db.auth()` on the ``$external`` database with the following
parameters:

.. toctree::
   :titlesonly:
   :hidden:

   Use ActiveDirectory </tutorial/configure-ldap-sasl-activedirectory>
   Use OpenLDAP </tutorial/configure-ldap-sasl-openldap>
   Use Native LDAP </tutorial/authenticate-nativeldap-activedirectory>
