.. _compactstructutedencdata-method:

# db.collection.compactStructuredEncryptionData() (mongosh method)

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for a language-specific driver, such as Node.js.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

## Definition

.. method:: db.collection.compactStructuredEncryptionData()

   This method provides a wrapper around the 
   `compactStructuredEncryptionData` command. This method
   only works on connections that have 
   `automatic encryption`
   enabled.

   :returns: A failure or success object.

## Compatibility

.. |command| replace:: method

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
