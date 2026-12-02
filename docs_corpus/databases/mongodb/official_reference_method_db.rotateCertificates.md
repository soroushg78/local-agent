========================================

# db.rotateCertificates() (mongosh method)

## Definition

.. versionadded:: 5.0

.. method:: db.rotateCertificates(message)

   Rotates the currently used :ref:`TLS certificates
   <rotated-certs-method>` for a `~bin.mongod` or
   `~bin.mongos` to use the updated values for these
   certificates defined in the :doc:`configuration file
   </reference/configuration-options>`.

   .. code-block:: javascript

      db.rotateCertificates(message)

   The `db.rotateCertificates()` method takes the following
   optional argument:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``message``
   
        - string
   
        - *optional* A message logged by the server to the log file and
          audit file.

   The `db.rotateCertificates()` method wraps the
   `rotateCertificates` command.

## Compatibility

This method is available in deployments hosted in the following environments: 

> **Note:** 

   This command is not supported in {+atlas+} clusters.
   For information on Atlas support for all commands, 
   see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

> **Note:** 

   Atlas automatically rotates the certificates. You don't need to run
   the ``rotateCertificates`` command when using Atlas. Use the
   ``rotateCertificates`` command only if you want to rotate the
   certificates manually.

## Output

The `db.rotateCertificates()` method returns a document with
the following field:

## Behavior

.. _rotated-certs-method:

Rotation includes the following certificates:

- :setting:`TLS Certificates <net.tls.certificateKeyFile>`
- :setting:`CRL (Certificate Revocation List) files <net.tls.CRLFile>`
  (on Linux and Windows platforms)
- :setting:`CA (Certificate Authority) files <net.tls.CAFile>`

To rotate one or more of these certificates:

#. Replace the certificate or certificates you wish to rotate on the
   filesystem, noting the following constraints:
   
   - Each new certificate must have the *same filename* and
     *same filepath* as the certificate it is replacing.

   - If rotating an encrypted :setting:`TLS Certificate
     <net.tls.certificateKeyFile>`, its password must be the same as
     the password for the old certificate (as specified to the
     :setting:`~net.tls.certificateKeyFilePassword` configuration file
     setting). Certificate rotation does not support the interactive
     password prompt.

#. Connect `~bin.mongosh` to the `~bin.mongod` or
   `~bin.mongos` instance that you wish to perform certificate
   rotation on.

#. Run `db.rotateCertificates()` to rotate the certificates used
   by the `~bin.mongod` or `~bin.mongos` instance.

When certificate rotation takes place:

- Existing connections to the `~bin.mongod` or
  `~bin.mongos` instance are not terminated, and will continue
  to use the old certificates.

- Any new connections will use the new certificates.

If you have configured :parameter:`OCSP <ocspEnabled>` for your
deployment, the `db.rotateCertificates()` method will also fetch
stapled OCSP responses during rotation.

The `db.rotateCertificates()` method may be run on a running
`~bin.mongod` or `~bin.mongos` regardless of replication
status.

Only one instance of `db.rotateCertificates()` or
`rotateCertificates` may run on each `~bin.mongod` or
`~bin.mongos` process at a time. Attempting to initiate a second
instance while one is already running will result in an error.

Incorrect, expired, revoked, or missing certificate files will cause the
certificate rotation to fail, but will not invalidate the existing
TLS configuration or terminate the running `~bin.mongod` or
`~bin.mongos` process.

If the `~bin.mongod` or `~bin.mongos` is running with
:option:`--tlsCertificateSelector <mongod --tlsCertificateSelector>` set
to ``thumbprint``, `db.rotateCertificates()` will fail and write
a warning message to the log file.

## Logging

On successful rotation, the subject names, thumbprints, and the
validity period of the server and cluster certificate thumbprints are
logged to the configured :ref:`log destination
<log-message-destinations>`. If `auditing` is
enabled, this information is also written to the audit log.

On Linux and Windows platforms, if a :setting:`CRL file
<net.tls.CRLFile>` is present, its thumbprint and validity period are
also logged to these locations.

## Required Access

.. |rotate-op| replace:: `db.rotateCertificates()` method

You must have the :authaction:`rotateCertificates` :ref:`action
<security-user-actions>` in order to use the |rotate-op|. The
:authaction:`rotateCertificates` action is part of the
:authrole:`hostManager` role.

## Example

The following operation rotates the certificates on a running
`~bin.mongod` instance, after having made the appropriate
updates to the configuration file to specify the updated certificate
information:

```javascript
db.rotateCertificates()
```

The following performs the same as above, but also writes a custom log
message at rotation time to the :ref:`log file
<log-message-destinations>` and `audit file`:

```javascript
db.rotateCertificates("message": "Rotating certificates")
```
