=================================

# db.fsyncUnlock() (mongosh method)

## Definition

.. method:: db.fsyncUnlock()

   Reduces the lock count on the server to renable write operations.

   .. |fsyncLockUnlock| replace:: the `db.fsyncLock` and
      ``db.fsyncUnlock()`` methods
   .. include:: /includes/fsync-mongos

   .. |dbcommand| replace:: `fsyncUnlock` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   .. include:: /includes/fsync-lock-method

   `db.fsyncUnlock()` is an administrative operation. Use this method
   to unlock a server or cluster after a :ref:`backup operation
   <backup-methods>`

   `db.fsyncUnlock()`  has the syntax:

   .. code-block:: javascript

      db.fsyncUnlock()

   The operation returns a document with the following fields:

   .. list-table::
      :widths: 30 70

      * - ``info``
        - Information on the status of the operation.

      * - ``lockCount``
        - The number of locks remaining on the instance after the operation.

      * - ``ok``
        - The status code.

   The `db.fsyncUnlock()` method wraps the
   `fsyncUnlock` command.

## Compatibility

This method is available in deployments hosted in the following environments:

> **Note:** 

   This command is not supported in {+atlas+} clusters.
   For information on Atlas support for all commands, 
   see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

### Compatibility with WiredTiger

## Example

Consider a situation where `db.fsyncLock()` has been issued two
times. The following `db.fsyncUnlock()` operation reduces the
locks taken by `db.fsyncLock()` by 1:

```javascript
db.fsyncUnlock()
```

The operation returns the following document:

```javascript
{ "info" : "fsyncUnlock completed", "lockCount" : Long(1), "ok" : 1 }
```

As the ``lockCount`` is greater than 0, the `~bin.mongod` instance
is locked against writes. To unlock the instance for writes, run
`db.fsyncLock()` again:

```javascript
db.fsyncUnlock()
```

The operation returns the following document:

```javascript
{ "info" : "fsyncUnlock completed", "lockCount" : Long(0), "ok" : 1 }
```

The :program:`mongod` instance is unlocked for writes.
