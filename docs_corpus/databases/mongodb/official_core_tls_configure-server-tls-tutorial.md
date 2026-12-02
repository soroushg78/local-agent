.. _develop-mongodb-locally-with-tls:

.. _configure-server-tls-tutorial:

# Configure TLS on Self-Managed Deployments

This tutorial shows you how to configure |tls| on a
self-managed replica set. Select an approach based on whether
you want to use intra-cluster :abbr:`mTLS (Mutual TLS)`, which is
required to enable X.509 authentication between nodes.

> **Note:** 

   These steps apply to self-managed MongoDB deployments.
   {+atlas+} clusters use |tls| by default. If you use |com|,
   configure TLS through your deployment management tool.

## Before You Begin

Before you start, verify that you have the following:

- A self-managed replica set in which each node has a hostname, such as
  ``localhost`` or ``mongo0.example.com``. TLS is not currently
  configured on any node in the replica set.

- TLS server certificates for each node that you obtained by following the
  `Obtain Server Certificates` tutorial, such
  as ``mongo0.pem``.

- A CA certificate to sign the server certificates, such as ``ca.pem``.

- Access to the |mongod| configuration file on each node.

- Access to {+mongosh+}.

## Steps

         .. step:: Restart the replica set members

            .. include:: /includes/tls/configure-server-deployment/step-restart-mongod-rolling.rst

         .. step:: Update the configuration to enforce TLS

            .. include:: /includes/tls/configure-server-deployment/step-change-to-require.rst

         .. step:: Restart the replica set members

            .. include:: /includes/tls/configure-server-deployment/step-restart-mongod-rolling.rst

         .. step:: Inspect logs to verify your TLS configuration

            After the rolling restart completes, inspect the logs on each
            node to verify that TLS is configured correctly. Your logs
            must include the following content to verify that mTLS and
            X.509 authentication are correctly configured:

            .. code-block:: json

               "msg":"Successfully authenticated",
               "attr": {
                 "isClusterMember":true,
                 "mechanism":"MONGODB-X509",
                 "user":"CN=mongo1.example.com,O=MongoDB,L=New York City,ST=New-York,C=US"
               }

            You should see a similar log message for each of the other
            two nodes in your replica set. For example, if you look at
            the logs on ``mongo0``, you should see messages similar to
            the above for ``mongo1`` and ``mongo2``.

## Next Steps

To learn how to connect to your deployment 
with a client application, continue to `configure-client-tls-tutorial`.
