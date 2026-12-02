.. _retryable-writes:

# Retryable Writes

Retryable writes let drivers retry specific write operations once after
network errors or if they cannot find a healthy :term:`primary` in the
`replica set` or :ref:`sharded cluster
<sharding-introduction>`.

## Compatibility

Retryable writes require:

Deployment Topologies
  A `replica set` or :ref:`sharded cluster
  <sharding-introduction>`. Not supported on :term:`standalone
  instances <standalone>`.

Storage Engine
  A storage engine with document-level locking, such as
  `WiredTiger` or :ref:`in-memory
  <storage-inmemory>`.

MongoDB Drivers
  Drivers compatible with MongoDB 3.6+.

  .. include:: /includes/3.6-drivers.rst

MongoDB Version
  MongoDB 3.6+ and ``featureCompatibilityVersion`` 3.6+ on all nodes.
  See `setFeatureCompatibilityVersion`.

Write Acknowledgment
  Writes with `/reference/write-concern` ``0`` are not retryable.

## Behaviors

### Retryable Writes and Multi-Document Transactions

`Transaction commit and abort operations` are
retryable. Drivers retry these operations once on error, even if
:urioption:`retryWrites` is ``false``.

Writes inside a transaction are not individually retryable, regardless
of value of :urioption:`retryWrites`.

For more information on transactions, see `/core/transactions`.

### Enabling Retryable Writes

MongoDB Drivers
  .. include:: /includes/extracts/4.2-changes-drivers-retryWrites-default.rst

`~bin.mongosh`
  `~bin.mongosh` enables retryable writes by default. To
  disable, use :option:`--retryWrites=false <mongosh --retryWrites>`:

  .. code-block:: bash

     mongosh --retryWrites=false

.. _retryable-write-ops:

### Retryable Write Operations

MongoDB retries the following operations if they have acknowledged write
concern (for example, `/reference/write-concern` cannot be
:writeconcern:`{w: 0} <\<number\>>`):

> **Note:** 

   Writes inside `transactions` are not
   individually retryable.

### Persistent Network Errors

By default, MongoDB retries writes **once**. One retry attempts to address
transient network errors and
`replica set elections`, but not
persistent network errors.

If you set ``timeoutMS``, MongoDB may retry writes multiple times. Retries
continue until one of the following conditions is true:

- The operation succeeds.
- The operation fails with a non-retryable error.
- The timeout expires.

### Failover Period

Drivers wait :urioption:`serverSelectionTimeoutMS` to find a new
primary before retrying. Retryable writes fail if failover takes longer
than this timeout.

> **Note:** 

   If a client is unresponsive for longer than
   :parameter:`localLogicalSessionTimeoutMinutes`, the write might
   retry and apply again when the client recovers.

### Diagnostics

`serverStatus` includes retryable write statistics in the
:serverstatus:`transactions` section.

### Retryable Writes Against ``local`` Database

Official drivers enable retryable writes by default. Writes to the
``local`` `database` fail unless you
disable retryable writes.

To disable, set :urioption:`retryWrites=false <retryWrites>` in the
`connection string`.

### Error Handling

Starting in MongoDB 6.1, if both the first and second attempt of a
retryable write fail without a single write being performed, MongoDB
returns an error with the ``NoWritesPerformed`` label.

The ``NoWritesPerformed`` label differentiates the results of batch
operations like `~db.collection.insertMany()`. In an
``insertMany`` operation, one of the following outcomes can occur:

Applications can use the ``NoWritesPerformed`` label to definitively
determine that no documents were inserted. This error reporting lets the
application maintain an accurate state of the database when handling
retryable writes.

In previous versions of MongoDB, an error is returned when both the
first and second attempts of a retryable write fail. However, there is
no distinction made to indicate that no writes were performed.

## Learn More

`retryable-reads`
