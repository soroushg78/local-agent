.. _csfle-reference-mongo-client:

# MongoClient Options for {+csfle-abbrev+}

## Overview

View information about the {+csfle+} ({+csfle-abbrev+})-specific
configuration options for ``MongoClient`` instances.

## {+title-auto-encrypt-options+}

Pass an ``{+auto-encrypt-options+}`` object to your ``MongoClient``
instance to specify {+csfle-abbrev+}-specific options.

The following table describes the structure of an
``{+auto-encrypt-options+}`` object:

.. _csfle-enc-options-example:

## Example

To view a code-snippet demonstrating how to use
``{+auto-encrypt-options+}`` to configure your
``MongoClient`` instance, select the tab corresponding to your driver:

.. composable-tutorial::
   :options: language-no-dependencies
   :defaults: java-sync

   .. selected-content::
      :selections: java-sync

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts.java
         :language: java
         :emphasize-lines: 3-8

   .. selected-content::
      :selections: nodejs

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts.js
         :language: javascript
         :emphasize-lines: 5-9

   .. selected-content::
      :selections: python

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts.py
         :language: python
         :emphasize-lines: 2-5

   .. selected-content::
      :selections: csharp

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts.cs
         :language: csharp
         :emphasize-lines: 2-6

   .. selected-content::
      :selections: go

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts.go
         :language: go
         :emphasize-lines: 1-5

   .. selected-content::
      :selections: shell

      .. literalinclude:: /includes/automatic-enc-options/code-snippets/opts-shell.js
         :language: javascript
         :emphasize-lines: 1-7

      .. tip:: Environment Variables

         If possible, consider defining the credentials provided in
         ``kmsProviders`` as environment variables, and then passing them
         to `~bin.mongosh` using the :option:`--eval
         <mongosh --eval>` option. This minimizes the chances of credentials
         leaking into logs.
