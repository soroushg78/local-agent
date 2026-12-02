=========================================

# db.collection.validate() (mongosh method)

.. wayfinding:: MongoDB with drivers
   
   .. wayfinding-description::

      .. include:: /includes/wayfinding-description.rst

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/java/sync/current/usage-examples/command/
      :id: java-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/java/reactive-streams-driver/current/write/run-command/
      :id: java-rs

   .. wayfinding-option:: https://mongodb.github.io/mongo-csharp-driver/2.29.0/api/MongoDB.Driver/MongoDB.Driver.IMongoDatabase.RunCommand.html
      :id: csharp

   .. wayfinding-option:: https://mongoc.org/libmongoc/current/mongoc_client_read_command_with_opts.html
      :id: c

   .. wayfinding-option:: https://mongocxx.org/api/mongocxx-3.11.0/classmongocxx_1_1v__noabi_1_1database.html#a1e11c0874c945f8bb9ca39f1a30c9271
      :id: cpp

   .. wayfinding-option:: https://pymongo.readthedocs.io/en/4.10.1/api/pymongo/database.html#pymongo.database.Database.validate_collection
      :id: pymongo

   .. wayfinding-option:: https://mongodb.github.io/node-mongodb-native/6.9/classes/Admin.html#validateCollection
      :id: nodejs

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/go/current/fundamentals/run-command/
      :id: go

   .. wayfinding-option:: https://www.mongodb.com/docs/php-library/current/run-command/
      :id: php

   .. wayfinding-option:: https://www.mongodb.com/docs/languages/scala/scala-driver/current/tutorials/command/
      :id: scala
   
   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/kotlin/coroutine/current/usage-examples/command/
      :id: kotlin-coroutine

   .. wayfinding-option:: https://mongodb.github.io/mongo-java-driver/5.2/apidocs/mongodb-driver-kotlin-sync/mongodb-driver-kotlin-sync/com.mongodb.kotlin.client/-mongo-database/run-command.html
      :id: kotlin-sync

   .. wayfinding-option:: https://www.mongodb.com/docs/mongoid/master/api/Mongoid/Contextual/Command.html
      :id: mongoid

   .. wayfinding-option:: https://www.mongodb.com/docs/drivers/rust/current/fundamentals/run-command/
      :id: rust

.. _validate-standalone-inconsistencies:

## Description

.. versionchanged:: 6.2

.. method:: db.collection.validate(<documents>)

   .. |dbcommand| replace:: `validate` command

   Validates a collection. The method scans a collection data and
   indexes for correctness and returns the result. For details of the
   output, see `validate-output`.

   Starting in version 5.0, the `db.collection.validate()`
   method can also fix inconsistencies in the collection.
   
   .. include:: /includes/fact-validate-standalone-inconsistencies.rst

   The `db.collection.validate()` method is a wrapper around
   the `validate` command.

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

## Syntax

The `db.collection.validate()` method has the following syntax:

```javascript
db.collection.validate( { 
   full: <boolean>,  // Optional
   repair: <boolean>,  // Optional, added in MongoDB 5.0
   checkBSONConformance: <boolean>  // Optional, added in MongoDB 6.2
} )
```

### Parameters

The `db.collection.validate()` method can take the
following optional document parameter with the fields:

## Behavior

### Performance

The `db.collection.validate()` method is potentially resource
intensive and may impact the performance of your MongoDB instance,
particularly on larger data sets.

The `db.collection.validate()` method obtains an exclusive lock
on the collection. This will block all reads and writes on the
collection until the operation finishes. When run on a secondary, the
operation can block all other operations on that secondary until it
finishes.

> **Note:** 

   Validation has exclusive lock requirements that affect performance
   on primaries and on secondaries that are servicing reads. Consider
   only running `db.collection.validate()` on nodes that are
   not servicing reads or writes.

   To minimize impact on the primary, the majority of the data-bearing
   (non-arbiter), voting members in the cluster must be available and
   must not have significant replication lag.

   To minimize the impact of the validation operation on client
   applications, run `db.collection.validate()` on a secondary
   node that is not servicing read requests. You can convert the
   current primary node to a secondary node, by running the
   `rs.stepDown()` method.

   To completely isolate the `db.collection.validate()`
   operation from client traffic, choose one of the following options:
   
   - Isolate a replica set member by following the :ref:`rolling
     maintenance procedure <perform-maint-on-replica-set>` to
     temporarily remove it from the cluster.
   - :ref:`Convert a secondary node
     <configure-hidden-replica-set-member>` to a replica set
     `hidden member` and perform the
     validation on the hidden node.

### Data Throughput Metrics

### Collection Validation Improvements

Starting in MongoDB 6.2, the `validate` command and
`db.collection.validate()` method:

- Check collections to ensure the
  `BSON documents` conform to the BSON
  specifications.
- Check `time series collections`
  for internal data inconsistencies.
- Have a new option ``checkBSONConformance`` that enables comprehensive
  BSON checks.

Starting in MongoDB 8.3, the ``validate`` command and ``db.collection.validate()``
method check collections to ensure a collection doesn't have any documents that
exceed 16 MB. 

## Examples

- To validate a collection ``myCollection`` using the default validation
  setting (specifically, `full: false`):

  .. code-block:: javascript

     db.myCollection.validate()

     db.myCollection.validate({ })

     db.myCollection.validate( { full: false } )

- To perform a full validation of collection ``myCollection``, specify
  `full: true`:

  .. code-block:: javascript

     db.myCollection.validate( { full: true } )

- To repair collection ``myCollection``, specify
  `repair: true`:

  .. code-block:: javascript

     db.myCollection.validate( { repair: true } )

- To perform additional BSON conformance checks in ``myCollection``,
  specify :ref:`checkBSONConformance: true
  <method-validate-checkBSONConformance>`:

  .. code-block:: javascript

    db.myCollection.validate( { checkBSONConformance: true } )

For details of the output, see `validate-output`.
