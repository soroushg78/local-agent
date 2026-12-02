===========================================================

# Authenticate Using Self-Managed SASL and LDAP with OpenLDAP

                    

> **Note:** 
 
   .. include:: /includes/LDAP-deprecated-introduction.rst

   To learn about alternative authentication methods, see
   `ldap-deprecation`.

MongoDB Enterprise provides support for proxy authentication of users.
This allows administrators to configure a MongoDB cluster to
authenticate users by proxying authentication requests to a specified
Lightweight Directory Access Protocol (LDAP) service.

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-libldap.rst

## Considerations

> **Note:** 

   .. include:: /includes/admonition-mongodb-enterprise-windows-ldap.rst

- Linux MongoDB servers support binding to an LDAP server via the
  ``saslauthd`` daemon.

- Use secure encrypted or trusted connections between clients and the
  server, as well as between ``saslauthd`` and the LDAP server. The
  LDAP server uses the ``SASL PLAIN`` mechanism, sending and receiving
  data in **plain text**. You should use only a trusted channel such as
  a VPN, a connection encrypted with TLS/SSL, or a trusted wired
  network.

## Configure ``saslauthd``

LDAP support for user authentication requires proper configuration of
the ``saslauthd`` daemon process as well as the MongoDB server.

.. _configure-mongodb-auth-users-openldap:

## Configure MongoDB
