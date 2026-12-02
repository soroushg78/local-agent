.. _x509-internal-authentication:

# Verify Cluster Membership with X.509 on Self-Managed MongoDB

MongoDB supports X.509 certificate authentication for use with a secure
`TLS/SSL connection`. Sharded cluster
members and replica set members can use X.509 certificates to verify
their membership to the cluster or the replica set instead of using
`keyfiles`. The membership authentication is
an internal process.

> **Note:** 

   .. include:: /includes/fact-tls-1.0.rst

.. |binary| replace:: MongoDB

Enabling internal authentication also enables 
`/core/authorization`. Clients must authenticate as a user in order to 
connect and perform operations in the deployment.

* See the `/tutorial/manage-users-and-roles` tutorial for 
  instructions on adding users to the deployment.

* See the `/tutorial/configure-x509-client-authentication` tutorial 
  for instructions on using X.509 certificates for user authentication.

.. _`default distribution of MongoDB`: http://mongodb.com/downloads
.. _`MongoDB Enterprise`: http://www.mongodb.com/products/mongodb-enterprise-advanced

> **Note:** 

   .. include:: /includes/extracts/security-prereq-configure-x509-member-authentication.rst

.. _x509-member-certificate:

## Member X.509 Certificate

> **Note:** 

   You must have valid X.509 certificates.

   .. include:: /includes/extracts/ssl-facts-x509-invalid-certificate.rst

### Certificate Requirements

## Configure Replica Set/Sharded Cluster

Outside of rolling upgrade procedures, every component of a :term:`replica
set` or :term:`sharded cluster` should use the same
``--clusterAuthMode`` setting to ensure it can securely connect to all
other components in the deployment.

For :term:`replica set` deployments, this includes all `~bin.mongod` 
members of the replica set.

For :term:`sharded cluster` deployments, this includes all `~bin.mongod` 
or `~bin.mongos` instances. 

> **Note:** 

   .. include:: /includes/extracts/default-bind-ip-security.rst

.. _configure-member-tls:

### Use Command-line Options (``tls``)

> **Note:** 

   The procedures in this section use the ``tls`` settings/option. For
   procedures using the deprecated ``ssl`` aliases, see
   `configure-member-ssl`.
   
   The ``tls`` settings/options provide **identical** functionality
   as the ``ssl`` options since MongoDB has always supported TLS 1.0
   and later.
   
   

      - id: "config"
        name: "TLS (Configuration File)"
        content: |

           .. code-block:: yaml

              security:
                 clusterAuthMode: x509
              net:
                 tls:
                    mode: requireTLS
                    certificateKeyFile: <path to its TLS/SSL certificate and key file>
                    CAFile: <path to root CA PEM file to verify received certificate>
                    clusterFile: <path to its certificate key file for membership authentication>
                 bindIp: localhost,<hostname(s)|ip address(es)>

           .. important::

              .. include:: /includes/extracts/ssl-facts-x509-ca-file.rst

           Include any additional options, TLS/SSL or otherwise, that
           are required for your specific configuration.

For more information, see `/tutorial/configure-ssl`.

.. _configure-member-ssl:

### Use Command-line Options (``ssl``)

> **Note:** 

   The procedures in this section use the deprecated ``ssl`` settings/option.
   For procedures that use ``tls`` aliases, see `configure-member-tls`.
   
   The ``tls`` settings/options provide **identical** functionality
   as the ``ssl`` options since MongoDB has always supported TLS 1.0
   and later.

            Include any additional options, TLS/SSL or otherwise, that
            are required for your specific configuration.

For more information, see `/tutorial/configure-ssl`.

## Additional Information

To upgrade from keyfile internal authentication to X.509 internal
authentication, see
`/tutorial/upgrade-keyfile-to-x509`.

To perform a rolling update of the certificates to new certificates
with different ``DN``, see
`/tutorial/rotate-x509-membership-certificates`.
