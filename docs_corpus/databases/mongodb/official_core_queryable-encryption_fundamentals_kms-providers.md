.. _qe-fundamentals-kms-providers:

# KMS Providers

## Overview

Learn about the {+kms-long+} ({+kms-abbr+}) providers {+in-use-encryption+}
supports.

.. _qe-reasons-to-use-remote-kms:

## Reasons to Use a Remote {+kms-long+}

Using a remote {+kms-long+} to manage your {+cmk-long+}
has the following advantages over using your local filesystem to host
it:

- Secure storage of the key with access auditing
- Reduced risk of access permission issues
- Availability and distribution of the key to remote clients
- Automated key backup and recovery
- Centralized encryption key lifecycle management

Additionally, for the following {+kms-abbr+} providers, your
{+kms-abbr+} remotely encrypts and decrypts your {+dek-long+}, ensuring
your {+cmk-long+} is never exposed to your {+qe+} or {+csfle-abbrev+} enabled
application:

- {+aws-long+} KMS
- {+azure-kv+}
- {+gcp-kms-abbr+}

## {+kms-long+} Tasks

In {+in-use-encryption+}, your {+kms-long+}:

- Creates and encrypts the {+cmk-long+}
- Encrypts the {+dek-long+}s created by your application
- Decrypts {+dek-long+}s

To learn more about {+cmk-long+}s and {+dek-long+}s, see
`qe-reference-keys-key-vaults`.

.. _qe-fundamentals-kms-providers-create-and-store:

### Create and Store your {+cmk-long+}

To create a {+cmk-long+}, configure your {+kms-long+} to generate your {+cmk-long+} as follows:

To view a tutorial that demonstrates how to create and store a
{+cmk-abbr+} in your preferred {+kms-abbr+},
see the :ref:`{+qe+} Automatic Encryption Tutorial
<qe-tutorial-automatic-encryption>` or :ref:`{+csfle-abbrev+}
Automatic Encryption Tutorial <csfle-tutorial-automatic-encryption>`.

.. _qe-fundamentals-kms-providers-encrypt:

### Create and Encrypt a {+dek-long+}

To create a {+dek-long+}:

- Instantiate a ``ClientEncryption`` instance in your
  {+qe+} or {+csfle-abbrev+} enabled application:

  * Provide a ``kmsProviders`` object that specifies the credentials
    your application uses to authenticate with your {+kms-abbr+} provider.

- Create a {+dek-long+} with the ``CreateDataKey`` method of the
  ``ClientEncryption`` object in your application.

  * Provide a ``dataKeyOpts`` object that specifies with which key
    your {+kms-abbr+} should encrypt your new {+dek-long+}.

To view a tutorial demonstrating how to create and encrypt a
{+dek-long+}, see the following resources:

- `{+qe+} Quick Start`
- :ref:`{+qe+} Automatic Encryption Tutorial
  <qe-tutorial-automatic-encryption>`
- `{+csfle-abbrev+} Quick Start`
- `{+csfle-abbrev+} Automatic Encryption Tutorial`

To view the structure of ``kmsProviders`` and ``dataKeyOpts`` objects
for all supported {+kms-abbr+} providers, see
`qe-fundamentals-kms-providers-supported-kms`.

.. _qe-fundamentals-kms-providers-supported-kms:

## Supported Key Management Services

The following sections of this page present the following information
for all {+kms-long+} providers:

- Architecture of {+in-use-encryption+} enabled client
- Structure of ``kmsProviders`` objects
- Structure of ``dataKeyOpts`` objects

Both {+qe+} and {+csfle-abbrev+} support the following {+kms-long+}
providers:

- `qe-fundamentals-kms-providers-aws`
- `qe-fundamentals-kms-providers-azure`
- `qe-fundamentals-kms-providers-gcp`
- `qe-fundamentals-kms-providers-kmip`
- `qe-fundamentals-kms-providers-local`

.. _qe-fundamentals-kms-providers-aws:

### Amazon Web Services KMS

This section provides information related to using
`AWS Key Management Service <https://aws.amazon.com/kms/>`_
in your {+qe+} or {+csfle-abbrev+} enabled application.

To view a tutorial demonstrating how to use AWS KMS in your
application, see :ref:`Overview: Enable Queryable Encryption
<qe-overview-enable-qe>` or `csfle-tutorial-automatic-aws`.

.. _qe-fundamentals-kms-providers-aws-architecture:

### Architecture

The following diagram describes the architecture of a
{+qe+} enabled application using {+aws-abbr+} KMS.

> **Note:** Client Can't Access {+cmk-long+}

   When using the preceding {+kms-long+}, your
   {+qe+} enabled application does not have access to
   your {+cmk-long+}.

.. _qe-kms-provider-object-aws:

### kmsProviders Object

The following table presents the structure of a ``kmsProviders``
object for AWS KMS:

To use automatic credential fetching, specify an empty object for
the ``aws`` credential. The driver then fetches credentials using
its standard AWS credential lookup flow:

```json
{ "aws": {} }
```

.. _qe-kms-datakeyopts-aws:

### dataKeyOpts Object

The following table presents the structure of a ``dataKeyOpts``
object for AWS KMS:

  :header-rows: 1
  :stub-columns: 1
  :widths: 30 15 45

  * - Field
    - Required
    - Description

  * - key
    - Yes
    - `Amazon Resource Number (ARN) <https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html#find-cmk-id-arn>`__
      of the master key.

  * - region
    - No
    - AWS region of your master key, e.g. "us-west-2"; required only if not specified in your ARN.

  * - endpoint
    - No
    - Custom hostname for the AWS endpoint if configured for your account.

.. _qe-fundamentals-kms-providers-azure:

### Azure Key Vault

This section provides information related to using
`Azure Key Vault
<https://azure.microsoft.com/en-us/services/key-vault/>`_
in your {+qe+} or {+csfle-abbrev+} enabled application.

To view a tutorial demonstrating how to use Azure Key Vault in your
application, see :ref:`Overview: Enable Queryable Encryption
<qe-overview-enable-qe>` or `csfle-tutorial-automatic-azure`.

.. _qe-fundamentals-kms-providers-azure-architecture:

### Architecture

The following diagram describes the architecture of a
{+qe+} enabled application using Azure Key Vault.

> **Note:** Client Can't Access {+cmk-long+}

   When using the preceding {+kms-long+}, your
   {+qe+} enabled application does not have access to
   your {+cmk-long+}.

.. _qe-kms-provider-object-azure:

### kmsProviders Object

The following table presents the structure of a ``kmsProviders``
object for Azure Key Vault:

  :header-rows: 1
  :stub-columns: 1
  :widths: 30 15 45

  * - Field
    - Required
    - Description

  * - azure.tenantId
    - Yes
    - Identifies the organization of the account.

  * - azure.clientId
    - Yes
    - Identifies the clientId to authenticate your registered application.

  * - azure.clientSecret
    - Yes
    - Used to authenticate your registered application.

  * - azure.identityPlatformEndpoint
    - No
    - Specifies a hostname and port number for the authentication server.
      Defaults to login.microsoftonline.com and is only needed for
      non-commercial Azure instances such as a government or China account.

To use an access token instead of service principal credentials,
specify the ``azure.accessToken`` field:

```json
{ "azure": { "accessToken": "<access token>"} }
```

To use automatic credential fetching, specify an empty object for
the ``azure`` credential. The driver then retrieves credentials
from the Azure Instance Metadata Service:

```json
{ "azure": {} }
```

.. _qe-kms-datakeyopts-azure:

### dataKeyOpts Object

The following table presents the structure of a ``dataKeyOpts`` object for
Azure Key Vault:

  :header-rows: 1
  :stub-columns: 1
  :widths: 30 15 45

  * - Field
    - Required
    - Description

  * - keyName
    - Yes
    - Name of the master key

  * - keyVersion
    - No, but strongly recommended
    - Version of the master key

  * - keyVaultEndpoint
    - Yes
    - URL of the key vault. For example:
      ``myVaultName.vault.azure.net``

> **Note:** 

    If you do not include a ``keyVersion`` field, {+azure-kv+} attempts
    to decrypt {+dek-long+}s using the latest {+cmk-long+}. If you
    rotate the {+cmk-abbr+} but do not :ref:`rewrap the
    {+dek-long+}s <qe-fundamentals-manage-keys>` with the new
    master key, attempting to decrypt an existing {+dek-abbr+}
    fails, since the {+dek-abbr+} is encrypted with the previous
    version of the {+cmk-abbr+}.

.. _qe-fundamentals-kms-providers-gcp:

### Google Cloud Platform KMS

This section provides information related to using
`Google Cloud Key Management <https://cloud.google.com/security-key-management>`_
in your {+qe+} or {+csfle-abbrev+} enabled application.

To view a tutorial demonstrating how to use GCP KMS in your
application, see :ref:`Overview: Enable Queryable Encryption
<qe-overview-enable-qe>` or `csfle-tutorial-automatic-gcp`.

.. _qe-fundamentals-kms-providers-gcp-architecture:

### Architecture

The following diagram describes the architecture of a
{+qe+} enabled application using GCP KMS.

> **Note:** Client Can't Access {+cmk-long+}

   When using the preceding {+kms-long+}, your
   {+qe+} enabled application does not have access to
   your {+cmk-long+}.

.. _qe-kms-provider-object-gcp:

### kmsProviders Object

The following table presents the structure of a ``kmsProviders``
object for GCP KMS:

To use an access token instead of service account credentials,
specify the ``accessToken`` field:

```json
{ "gcp": { "accessToken": "<access token>" } }
```

To use automatic credential fetching, specify an empty object for
the ``gcp`` credential. The driver then retrieves credentials from
the GCP metadata service:

```json
{ "gcp": {} }
```

.. _qe-kms-datakeyopts-gcp:

### dataKeyOpts Object

The following table presents the structure of a ``dataKeyOpts`` object for
GCP KMS:

.. _qe-fundamentals-kms-providers-kmip:

### KMIP

This section provides information related to using a
`KMIP <https://docs.oasis-open.org/kmip/spec/v1.0/os/kmip-spec-1.0-os.html>`_
compliant {+kms-long+} in your {+qe+} or {+csfle-abbrev+} enabled application.

To learn how to set up KMIP with HashiCorp Vault, see `Manage client encryption keys with Vault as a KMIP server
<https://developer.hashicorp.com/vault/tutorials/enterprise/kmip-engine>`__ in the
HashiCorp Vault documentation.

### Architecture

The following diagram describes the architecture of a
{+qe+} enabled application using a {+kmip-kms+}.

> **Note:** Client Accesses {+cmk-long+}

   When your {+qe+} enabled application uses
   a {+kmip-kms+} without specifying the ``delegated`` option, your application
   directly accesses your {+cmk-long+}. To avoid directly accessing your
   {+cmk-abbr+}, you can set the ``delegated`` option to ``true`` in your
   `dataKeyOpts object`.

### kmsProviders Object

The following table presents the structure of a ``kmsProviders``
object for a KMIP compliant {+kms-long+}:

> **Note:** Authenticate through TLS/SSL

   Your {+qe+} enabled application authenticates through
   :abbr:`TLS/SSL (Transport Layer Security/Secure Sockets Layer)`
   when using KMIP.

.. _qe-fundamentals-kms-providers-kmip-datakeyopts:

### dataKeyOpts Object

The following table presents the structure of a ``dataKeyOpts`` object
for a KMIP compliant {+kms-long+}:

.. _qe-fundamentals-kms-providers-local:

### Local Key Provider

This section provides information related to using a Local Key Provider in your {+qe+} or
{+csfle-abbrev+} enabled application.

> **Note:** Secure your Local Key File in Production

   We recommend storing your {+cmk-long+}s in a remote :wikipedia:`{+kms-long+}
   <Key_management#Key_management_system>` ({+kms-abbr+}). To learn how to use
   a remote {+kms-abbr+} in your {+qe+} implementation, see the 
   :ref:`<qe-tutorial-automatic-encryption>` guide.
   
   If you choose to use a local key provider in production, exercise great
   caution and do not store it on the file system. Consider injecting the key
   into your client application using a sidecar process, or use another 
   approach that keeps the key secure. 

To view a tutorial demonstrating how to use a Local Key Provider
for testing {+qe+}, see the `{+qe+} Quick Start`
or `{+csfle-abbrev+} Quick Start`.

### Architecture

When you use a Local Key Provider for testing, your application
retrieves your {+cmk-long+} from the computer it runs on. To
use a Local Key Provider in production, use an approach that doesn't store the
key on the file system. For example, you can inject the key into the client
process via a sidecar.

The following diagram describes the architecture of a {+qe+}-enabled
application using a Local Key Provider.

### kmsProviders Object

The following table presents the structure of a ``kmsProviders``
object for a Local Key Provider:

  :header-rows: 1
  :stub-columns: 1
  :widths: 30 15 45

  * - Field
    - Required
    - Description

  * - key
    - Yes
    - The master key used to encrypt/decrypt data keys.
      The master key is passed as a base64 encoded string.

### dataKeyOpts Object

When you use a Local Key Provider, you specify your {+cmk-long+}
through your ``kmsProviders`` object.
