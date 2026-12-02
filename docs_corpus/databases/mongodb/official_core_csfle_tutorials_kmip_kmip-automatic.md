.. _csfle-tutorial-automatic-kmip:

# Use Automatic {+csfle+} with KMIP

## Overview

This guide shows you how to build a {+csfle+} ({+csfle-abbrev+})-enabled
application using a Key Management Interoperability Protocol
(KMIP)-compliant key provider.

After you complete the steps in this guide, you should have:

- A {+cmk-long+} hosted on a {+kmip-kms+}.
- A working client application that inserts {+in-use-docs+}
  using your {+cmk-long+}.

## Before You Get Started

Before you begin this tutorial, complete the following prerequisite steps:

1. Download the {+shared-library+} from the :website:`MongoDB Download Center </try/download/enterprise>`.
   Navigate to the :guilabel:`MongoDB Enterprise Server Download` section and select the follow options:
   
   - In the :guilabel:`Version` dropdown, select the version marked as ``"current"``.
   - In the :guilabel:`Platform` dropdown, select your platform.
   - In the :guilabel:`Package` dropdown, select ``crypt_shared``.
   
   Extract the archive and save the path to the shared library file for future use.

   .. note:: Query Analysis Component

      The {+shared-library+} is a preferred alternative to ``mongocryptd`` and
      does not require spawning a new process to perform automatic encryption.
      This tutorial uses the {+shared-library+}. 

2. Configure a MongoDB Atlas cluster or a local replica set deployment, and save your
   connection string for future use. To learn more, see the `unified-get-started`
   tutorial.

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

Select the programming language for which you want to see code examples for from
the dropdown menu below. 

.. composable-tutorial::
   :options: language-no-dependencies
   :defaults: nodejs

   Full Application Code

   .. selected-content::
      :selections: java-sync

      `Complete Java Application <{+sample-app-url-csfle+}/java/kmip/reader/>`__
   
   .. selected-content::
      :selections: nodejs

      `Complete Node.js Application <{+sample-app-url-csfle+}/node/kmip/reader/>`__

   .. selected-content::
      :selections: python

      `Complete Python Application <{+sample-app-url-csfle+}/python/kmip/reader/>`__

   .. selected-content::
      :selections: csharp

      `Complete C# Application <{+sample-app-url-csfle+}/dotnet/kmip/reader/CSFLE/>`__

   .. selected-content::
      :selections: go

      `Complete Go Application <{+sample-app-url-csfle+}/go/kmip/reader/>`__

   Set Up the KMS

   .. note::

      ``mongod`` reads the KMIP configuration at startup. By default, the
      server uses KMIP protocol version 1.2.

      To connect to a version 1.0 or 1.1 KMIP server, use the 
      :setting:`useLegacyProtocol <security.kmip.useLegacyProtocol>`
      setting.

   .. selected-content::
      :selections: nodejs

      .. include:: /includes/csfle/nodejs-kmip.rst

   .. selected-content::
      :selections: java-sync

      .. include:: /includes/csfle/java-sync-kmip.rst

   .. selected-content::
      :selections: python

      .. include:: /includes/csfle/python-kmip.rst

   .. selected-content::
      :selections: csharp

      .. include:: /includes/csfle/csharp-kmip.rst

   .. selected-content::
      :selections: go

      .. include:: /includes/csfle/go-kmip.rst

## Learn More

To learn how {+csfle-abbrev+} works, see
:ref:`<csfle-fundamentals>`.

To learn more about the topics mentioned in this guide, see the
following links:

- Learn more about CSFLE components on the `Reference` page.
- Learn how {+cmk-long+}s and {+dek-long+}s work on the :ref:`<qe-reference-keys-key-vaults>` page.
- See how KMS Providers manage your CSFLE keys on the :ref:`<qe-fundamentals-kms-providers>` page.
