.. _authentication:

# Authentication on Self-Managed Deployments

                 

.. dismissible-skills-card::
   :skill: Secure MongoDB Self-Managed: AuthN and AuthZ
   :url: https://learn.mongodb.com/skills/?openTab=security

> **Note:** 
 
   .. include:: /includes/LDAP-deprecated-introduction.rst

   To learn about alternative authentication methods, see
   `ldap-deprecation`.

Authentication is the process of verifying the identity of a client.
When access control (`authorization`) is
enabled, MongoDB requires all clients to authenticate themselves
to determine their access.

Authentication and `authorization` are
distinct:

- **Authentication** verifies the identity of a `user`.
- **Authorization** determines the verified user's access to resources
  and operations.

.. |page-topic| replace:: :atlas:`configure authentication through the UI </atlas-ui-authentication/>`

## Getting Started

To get started using access control, follow these tutorials:

- `enable-access-control`
- `create-users`
- `authentication-auth-as-user`

.. _available-authentication-mechanisms:
.. _security-authentication-mechanisms:

## Authentication Mechanisms

   * - MongoDB Atlas (M10 and above)
     - |checkmark|
     - |checkmark|
     - 
     - |checkmark|
     - |checkmark|
     - |checkmark|

   * - MongoDB Atlas (Free and Flex Tiers)
     - |checkmark|
     - |checkmark|
     -
     -
     -
     - |checkmark|

   * - MongoDB Atlas (Flex)
     - |checkmark|
     - |checkmark|
     -
     -
     -
     - |checkmark|

.. _authentication-mechanism-default:

### SCRAM Authentication

:doc:`Salted Challenge Response Authentication Mechanism (SCRAM)
</core/security-scram>` is the default authentication mechanism for
MongoDB.

For more information on SCRAM and MongoDB, see:

- `SCRAM Authentication`
- `scram-client-authentication`

.. _authentication-mechanism-x509:

### X.509 Certificate Authentication

MongoDB supports :doc:`X.509 certificate authentication
</core/security-x.509>` for client authentication and internal
authentication of the members of replica sets and sharded clusters.
X.509 certificate authentication requires a secure :doc:`TLS/SSL
connection </tutorial/configure-ssl>`.

To use MongoDB with X.509, you must use valid certificates generated and
signed by a certificate authority. The client X.509 certificates
must meet the :ref:`client certificate requirements
<client-x509-certificates-requirements>`.

For more information on X.509 and MongoDB, see:

- `X.509 Certificate Authentication`
- `x509-client-authentication`

.. _security-auth-kerberos:

### Kerberos Authentication

`MongoDB Enterprise
<http://www.mongodb.com/products/mongodb-enterprise-advanced>`_
supports `Kerberos Authentication`. Kerberos is
an industry standard authentication protocol for large client/server
systems that provides authentication using short-lived tokens that are
called tickets.

To use MongoDB with Kerberos, you must have a properly configured
Kerberos deployment, configured :ref:`Kerberos service principals
<kerberos-service-principal>` for MongoDB, and a :ref:`Kerberos user
principal <kerberos-user-principal>` added to MongoDB.

For more information on Kerberos and MongoDB, see:

- `Kerberos Authentication`
- `/tutorial/control-access-to-mongodb-with-kerberos-authentication`
- `/tutorial/control-access-to-mongodb-windows-with-kerberos-authentication`

.. _security-auth-ldap:

### LDAP Proxy Authentication

`MongoDB Enterprise
<http://www.mongodb.com/products/mongodb-enterprise-advanced>`_
and `MongoDB Atlas
<https://www.mongodb.com/atlas/database>`__ support
`LDAP Proxy Authentication` proxy
authentication through a Lightweight Directory Access Protocol (LDAP)
service.

For more information on LDAP and MongoDB, see:

- `LDAP Proxy Authentication`
- `/tutorial/configure-ldap-sasl-activedirectory`
- `/tutorial/configure-ldap-sasl-openldap`
- `/tutorial/authenticate-nativeldap-activedirectory`

These mechanisms allow MongoDB to integrate into your
existing authentication system.

### OpenID Connect Authentication

MongoDB Enterprise supports OpenID Connect authentication. OpenID 
Connect is an authentication layer built on top of OAuth2. You can use OpenID 
Connect to configure single sign-on between your MongoDB database and a third-party 
|idp-abbr|.

For more information on OpenID Connect and MongoDB, see:

- `OpenID Connect Authentication`

- `Configure MongoDB with OpenID Connect` 

- `OpenID Connect <https://auth0.com/docs/authenticate/protocols/openid-connect-protocol>`_  

## Internal / Membership Authentication

In addition to verifying the identity of a client, MongoDB can require
members of replica sets and sharded clusters to :ref:`authenticate
their membership <inter-process-auth>` to their respective
replica set or sharded cluster.

.. toctree::
   :titlesonly:
   :hidden:

   Kerberos </core/kerberos>
   LDAP Proxy </core/security-ldap>
   OIDC/OAuth 2.0 </core/oidc/security-oidc>
   Internal </core/security-internal-authentication>
   Localhost Exception </core/localhost-exception>
   Users </core/security-users>
