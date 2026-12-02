====================================

# db.shutdownServer() (mongosh method)

.. versionchanged:: 5.0

.. method:: db.shutdownServer()

   Shuts down the current `~bin.mongod` or `~bin.mongos`
   process cleanly and safely. You must issue the
   `db.shutdownServer()` operation against the 
   :term:`admin database`.

   `db.shutdownServer()` has this syntax:

   .. code-block:: javascript

      db.shutdownServer({ 
        force: <boolean>,
        timeoutSecs: <int> 
      })

   The method takes these fields:

   .. list-table::
      :header-rows: 1
      :widths: 20 80

      * - Field
        - Description

      * - `force`

        - .. _shutdownServer-method-force:
        
          Optional. Specify ``true`` to force the `~bin.mongod`
          or `~bin.mongos` to shut down. Force shutdown
          interrupts any ongoing operations on the `~bin.mongod`
          or `~bin.mongos` and may result in unexpected
          behavior.

          You can pause and resume in-progress index builds using 
          ``force``. See `method-shutdown-replica-set` for more 
          information.

      * - `timeoutSecs`

        - .. _shutdownServer-method-timeoutSecs:
        
          Optional.

          .. _shutdownServer-method-quiesce-period:

          .. |force| replace:: `force`
          .. |timeout| replace:: `timeoutSecs`

          .. include:: /includes/quiesce-period.rst

This operation provides a wrapper around the `shutdown`
command.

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

## Behavior

For a `~bin.mongod` started *with* `authentication`, you
must run `db.shutdownServer()` over an authenticated connection.
See `method-shutdown-access-control` for more information.

For a `~bin.mongod` started *without* `authentication`, you
must run `db.shutdownServer()` from a client connected to the
localhost interface. For example, run `~bin.mongosh` with the
:option:`--host "127.0.0.1" <mongosh --host>` option on the same host
machine as the `~bin.mongod`.

.. _method-shutdown-replica-set:

### ``db.shutdownServer()`` on Replica Set Members

`db.shutdownServer()` fails if the `~bin.mongod` replica
set member is running certain operations such as :ref:`index builds
<index-operations-replicated-build>`. You can specify :ref:`force: true
<shutdownServer-method-force>` to save index build progress to disk. 
The `~bin.mongod` recovers the index build when it restarts 
and continues from the saved checkpoint.

### Shutting Down the Replica Set Primary, Secondary, or ``mongos``

Starting in MongoDB 5.0, `~bin.mongod` and `~bin.mongos`
enter a quiesce period to allow any ongoing database operations to
complete before shutting down.

If a `~bin.mongod` :term:`primary` receives a shut down request,
the primary:

#. Attempts to step down to a :term:`secondary`.

   If the step down fails and a:

   - `shutdown` or `db.shutdownServer()` command
     was run, `~bin.mongod` only continues the shut down steps
     if the |force| field is true, or a
   
   - ``SIGTERM`` signal was sent to `~bin.mongod`,
     `~bin.mongod` always continues the shut down steps.

#. Enters the quiesce period.

#. Ends any remaining database operations.

#. Shuts down.

For a `~bin.mongod` :term:`secondary` or `~bin.mongos`
shut down request, the quiesce period is entered after a shut down was
requested.

The quiesce period is specified by the:

- |timeout| field if a `shutdown` or
  `db.shutdownServer()` command was run, or

- :parameter:`shutdownTimeoutMillisForSignaledShutdown` server
  parameter if a ``SIGTERM`` signal was sent to `~bin.mongod`,
  or
  
- :parameter:`mongosShutdownTimeoutMillisForSignaledShutdown` server
  parameter if a ``SIGTERM`` signal was sent to `~bin.mongos`.

Clients cannot open new connections to a `~bin.mongod` or
`~bin.mongos` that is shutting down.

|timeout| specifies a time period in seconds. The default is:

- 15 seconds starting in MongoDB 5.0.
- 10 seconds in MongoDB versions earlier than 5.0.

`~bin.mongod` uses |timeout| as follows:

- If the current node is the :term:`primary` node of a replica set,
  ``mongod`` waits for a period of up to the number of seconds specified
  by the |timeout| field for an electable node to catch up before
  stepping down the primary node. For details about the catch up time,
  see :term:`replication lag <replication lag>`.
- If the current node is in the :replstate:`SECONDARY` state after
  stepping down from being the primary, any remaining time specified in
  |timeout| is used for a quiesce period, which allows existing
  operations to complete. New operations are sent to other replica set
  nodes.

Starting in MongoDB 5.0, `~bin.mongos` uses |timeout| as a
quiesce period, which allows existing operations to complete. New
operations are sent to other `~bin.mongos` nodes. In MongoDB
versions earlier than 5.0, `~bin.mongos` shuts down immediately
and does not use |timeout|.

> **Note:** 

   Force shutdown of the primary can result in the 
   `rollback` of any writes not 
   yet replicated to a secondary.

.. _method-shutdown-access-control:

## Access Control

To run `db.shutdownServer()` on a `~bin.mongod`
enforcing `authentication`, the authenticated user *must* have the
`db.shutdownServer()` privilege. For example, a user with the
built-in role :authrole:`hostManager` has the appropriate permissions.

## Examples

### Shut down a ``mongod``

```javascript
db.getSiblingDB("admin").shutdownServer()
```

### Force Shut Down a ``mongod``

```javascript
db.getSiblingDB("admin").shutdownServer({ "force" : true })
```

### Shut Down a Primary ``mongod`` With Longer Timeout

```javascript
db.getSiblingDB("admin").shutdownServer({ "timeoutSecs": 60 })
```
