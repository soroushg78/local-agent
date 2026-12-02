.. _manual-csfle-feature:

# {+csfle+}

## Introduction

{+csfle+} ({+csfle-abbrev+}) enables you to encrypt data in your
application before you send it over the network to MongoDB. With
{+csfle-abbrev+} enabled, no MongoDB product has access to your
data in an unencrypted form.

You can set up {+csfle-abbrev+} using the following mechanisms:

- Automatic Encryption: Enables you to perform encrypted read and
  write operations without adding explicit calls to encrypt and
  decrypt fields.
- {+manual-enc-title+}: Enables you to perform encrypted read and write
  operations through your MongoDB driver's encryption library. You must
  specify the logic for encryption with this library throughout your
  application.

## Considerations

When implementing an application that uses {+csfle+}, consider the points listed in `Security Considerations`.

For limitations, see :ref:`{+csfle-abbrev+} limitations
<csfle-reference-encryption-limits>`.

For recommendations on hardening production deployments that use
{+csfle-abbrev+}, see `in-use-encryption-best-practices`.

### Compatibility

To learn which MongoDB server products and drivers support {+csfle-abbrev+}, see `csfle-compatibility-reference`.

## Features

To learn about the security benefits of {+csfle-abbrev+} for your
applications, see the :ref:`<csfle-features>` page.

## Installation

To learn what you must install to use {+csfle-abbrev+}, see
the :ref:`<csfle-install>` page.

## Quick Start

To start using {+csfle-abbrev+}, see the :ref:`<csfle-quick-start>`.

Throughout this guide, code examples use placeholder text. 
Before you run the examples, substitute your own values for 
these placeholders.

For example:

```go
dek_id := "<Your Base64 DEK ID>"
```

You would replace everything between quotes with your {+dek-abbr+} ID.

```go
dek_id := "abc123"
```

## Fundamentals

To learn how {+csfle-abbrev+} works and how to set it up, see the
:ref:`<csfle-fundamentals>` section.

The fundamentals section contains the following pages:

- `csfle-fundamentals-automatic-encryption`
- `csfle-fundamentals-manual-encryption`
- `csfle-fundamentals-create-schema`
- `csfle-fundamentals-manage-keys`
- `csfle-reference-encryption-algorithms`

## Tutorials

To learn how to perform specific tasks with {+csfle-abbrev+}, see the
:ref:`<csfle-tutorials>` section.

## Reference

To learn about encryption key management, see `qe-reference-keys-key-vaults`.

For reference on {+csfle-abbrev+}-enabled applications, see the
`csfle-reference` section:

- `csfle-reference-encryption-limits`
- `csfle-reference-encryption-schemas`
- `csfle-reference-server-side-schema`
- `csfle-reference-automatic-encryption-supported-operations`
- `csfle-reference-mongo-client`
- `csfle-reference-encryption-components`
- `csfle-reference-decryption`
- `csfle-reference-cryptographic-primitives`
- `csfle-reference-mongocryptd`
- `csfle-reference-libmongocrypt`

.. toctree::
   :titlesonly:

   Features </core/csfle/features>
   Installation </core/csfle/install>
   Quick Start </core/csfle/quick-start>
   Fundamentals </core/csfle/fundamentals>
   Tutorials </core/csfle/tutorials>
   Reference </core/csfle/reference>
