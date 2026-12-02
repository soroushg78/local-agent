==========================

# rs.conf() (mongosh method)

## Definition

.. method:: rs.conf()

   Returns a document that contains the current :term:`replica set`
   configuration.

   .. |dbcommand| replace:: `replSetGetConfig` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   .. include:: /includes/extracts/4.4-replSetGetConfiguration-commitmentStatus.rst
   
.. |moreinfo| replace:: The option is only available with the `replSetGetConfig`
   command.

## Compatibility

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Output Example

The following document provides a representation of a replica set
configuration document. The configuration of your replica set may
include only a subset of these settings:

```none
{
  _id: <string>,
  version: <int>,
  term: <int>,
  protocolVersion: <number>,
  writeConcernMajorityJournalDefault: <boolean>,
  configsvr: <boolean>,
  members: [
    {
      _id: <int>,
      host: <string>,
      arbiterOnly: <boolean>,
      buildIndexes: <boolean>,
      hidden: <boolean>,
      priority: <number>,
      tags: <document>,
      secondaryDelaySecs: <int>,
      votes: <number>
    },
    ...
  ],
  settings: {
    chainingAllowed : <boolean>,
    heartbeatIntervalMillis : <int>,
    heartbeatTimeoutSecs: <int>,
    electionTimeoutMillis : <int>,
    catchUpTimeoutMillis : <int>,
    getLastErrorModes : <document>,
    getLastErrorDefaults : <document>,
    replicaSetId: <ObjectId>
  }
}
```

For description of the configuration settings, see
`/reference/replica-configuration`.

.. method:: rs.config()

   `rs.config()` is an alias of `rs.conf()`.
