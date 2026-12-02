.. _qe-manual-feature-qe:

# {+qe+}

## Introduction

{+qe+} lets you perform the following tasks:

- Encrypt sensitive data fields from the client-side.
- Store sensitive data fields as fully randomized encrypted data on the database
  server-side.
- Run expressive queries on the encrypted data.

The server has no knowledge of the data it processes.

Sensitive data is encrypted throughout its lifecycle: in-transit,
at-rest, in-use, in logs, and in backups. Data is decrypted only
on the client-side, since only you have access to the encryption
keys.

{+qe+} introduces an industry-first, fast, searchable encryption
scheme developed by the pioneers in encrypted search. The feature
supports equality, range, prefix, suffix, and substring queries.

.. _manual-qe-mechanisms:

You can set up {+qe+} using the following mechanisms:

- Automatic Encryption: Enables you to perform encrypted read and
  write operations without adding explicit calls to encrypt and
  decrypt fields.
- {+manual-enc-title+}: Enables you to perform encrypted read and write
  operations through your MongoDB driver's encryption library. You must
  specify the logic for encryption with this library throughout your
  application.

## Considerations

When implementing an application that uses {+qe+}, consider the points listed
in `Security Considerations`.

For limitations, see :ref:`{+qe+} limitations
<qe-reference-encryption-limits>`.

For recommendations on hardening production deployments that use {+qe+},
see `in-use-encryption-best-practices`.

### Compatibility

To learn which MongoDB server products and drivers support {+qe+}, see
`qe-compatibility-reference`.

### MongoDB Support Limitations

Enabling {+qe+} on a collection redacts fields from some diagnostic
commands and omits some operations from the query log. This limits the
data available to MongoDB support engineers, especially when
analyzing query performance. To measure the impact of operations against
encrypted collections, use a third party application performance
monitoring tool to collect metrics.

For details, see `qe-redaction`.

## Features

To learn about the security benefits of {+qe+} for your
applications, see the :ref:`<qe-features>` page.

## Installation

To learn what you must install to use {+qe+}, see
the :ref:`<qe-install>` and :ref:`<qe-csfle-install-library>` pages.

## Quick Start

To start using {+qe+}, see the :ref:`<qe-quick-start>`.

## Fundamentals

To learn about encryption key management, see `qe-reference-keys-key-vaults`.

To learn how {+qe+} works, see the :ref:`<qe-fundamentals>` section,
which contains the following pages:

- `qe-fundamentals-encrypt-query`
- `qe-create-encryption-schema`
- `qe-fundamentals-collection-management`
- `qe-fundamentals-manual-encryption`
- `qe-fundamentals-manage-keys`

## Tutorials

To learn how to perform specific tasks with {+qe+}, see the
:ref:`<qe-tutorials>` section.

## Reference

For reference, see the `qe-reference` section.

The reference section contains the following pages:

- `qe-reference-encryption-limits`
- `qe-reference-automatic-encryption-supported-operations`
- `qe-reference-mongo-client`

.. toctree::
   :titlesonly:

   Features </core/queryable-encryption/features>
   Best Practices </core/queryable-encryption/best-practices>
   Quick Start </core/queryable-encryption/quick-start>
   Fundamentals </core/queryable-encryption/fundamentals>
   Tutorials </core/queryable-encryption/tutorials>
   Reference </core/queryable-encryption/reference>
