.. _csfle-quick-start:
.. _csfle-guide-intro:
.. _download-example-project:

# {+csfle-abbrev+} Quick Start

.. composable-tutorial::
   :options: language-no-dependencies
   :defaults: python

   Overview

   In this tutorial, you can learn how to use automatic {+csfle+} ({+csfle-abbrev+})
   and a MongoDB driver to encrypt a document.

   The tutorial includes the following sections:

   - **Set Up Your Project**: Set up your project files
     and assign required variables.
   - **Configure Encryption**: Create an encryption key
     and configure your application for {+csfle+}.
   - **Perform Encrypted Operations**: Insert and query
     encrypted documents.

   .. important:: Do Not Use this Application In Production

      Since this example application stores an encryption key on your
      application's filesystem, you risk unauthorized access to the key or
      loss of the key to decrypt your data.

      To view a tutorial that demonstrates how to create a production-ready
      {+csfle-abbrev+}-enabled application, see
      :ref:`<csfle-tutorial-automatic-encryption>`.

   Prerequisites

   .. include:: /includes/set-up-section.rst

   Full Application Code

   .. selected-content::
      :selections: java-sync

      `Complete Java Application <{+sample-app-url-csfle-new+}/java/src/main/java/com/mongodb/csfle/>`__

   .. selected-content::
      :selections: nodejs

      `Complete Node.js Application <{+sample-app-url-csfle-new+}/nodejs/>`__

   .. selected-content::
      :selections: python

      `Complete Python Application <{+sample-app-url-csfle-new+}/python/>`__

   .. selected-content::
      :selections: csharp

      `Complete C# Application <{+sample-app-url-csfle-new+}/csharp/>`__

   .. selected-content::
      :selections: go

      `Complete Go Application <{+sample-app-url-csfle-new+}/go/>`__

   .. selected-content::
      :selections: ruby

      `Complete Ruby Application <{+sample-app-url-csfle-new+}/ruby/>`__

   Tutorial

   .. selected-content::
      :selections: java-sync

      .. include:: /includes/csfle/javasync-quickstart-steps.rst

   .. selected-content::
      :selections: nodejs

      .. include:: /includes/csfle/nodejs-quickstart-steps.rst

   .. selected-content::
      :selections: python

      .. include:: /includes/csfle/python-quickstart-steps.rst

   .. selected-content::
      :selections: csharp

      .. include:: /includes/csfle/csharp-quickstart-steps.rst

   .. selected-content::
      :selections: go

      .. include:: /includes/csfle/go-quickstart-steps.rst

   .. selected-content::
      :selections: ruby

      .. include:: /includes/csfle/ruby-quickstart-steps.rst

## Learn More

To learn how to create a production-ready {+csfle-abbrev+} with a remote
KMS, see the :ref:`<csfle-tutorial-automatic-encryption>`.

To learn how {+csfle-abbrev+} works, see
:ref:`<csfle-fundamentals>`.

To learn more about the topics mentioned in this guide, see the
following resources:

- `{+cmk-long+}s`
- `{+kms-long+} providers`
- `{+dek-long+}s`
- `{+key-vault-long+}s`
- `Encryption Schemas`
- `mongocryptd`
- `{+csfle-abbrev+}-specific MongoClient settings`
- `Automatic {+csfle-abbrev+} Writes`
