.. _manage-mongodb-processes:

# Configure Self-Managed ``mongod`` Processes

                 

MongoDB runs as a standard program. You can start MongoDB from a
command line by issuing the `~bin.mongod` command and specifying
options.  For a list of options, see the `~bin.mongod`
reference.

The following examples assume the directory containing the
`~bin.mongod` process is in your system paths. The
`~bin.mongod` process is the primary database process that runs on
an individual server. `~bin.mongos` provides a coherent MongoDB
interface equivalent to a `~bin.mongod` from the perspective of a
client. The `~bin.mongosh` binary provides the administrative
shell.

This document discusses the `~bin.mongod` process; however,
some portions of this document may be applicable to `~bin.mongos`
instances.

.. _start-mongod-processes:

## Start ``mongod`` Processes

By default, MongoDB listens for connections from clients on port
``27017``, and stores data in the ``/data/db`` directory.

On Windows, this path is on the drive from which you start MongoDB. For
example, if you do not specify a :option:`--dbpath <mongod --dbpath>`, starting a MongoDB
server on the ``C:\`` drive stores all data files in ``C:\data\db``.

To start MongoDB using all defaults, issue the following command at
the system shell:

```bash
mongod
```

### Specify a Data Directory

If you want `~bin.mongod` to store data files at a path *other
than* ``/data/db`` you can specify a :setting:`~storage.dbPath`. The
:setting:`~storage.dbPath` must exist before you start `~bin.mongod`. If it
does not exist, create the directory and the permissions so that
`~bin.mongod` can read and write data to this path. For more
information on permissions, see the :doc:`security operations
documentation </administration/security-checklist>`.

To specify a :setting:`~storage.dbPath` for `~bin.mongod` to use as a data
directory, use the :option:`--dbpath <mongod --dbpath>` option. The
following invocation will start a `~bin.mongod` instance and store
data in the ``/srv/mongodb`` path

```bash
mongod --dbpath /srv/mongodb/
```

> **Note:** 

   .. include:: /includes/fact-mongod-mongos-ftdc-thread.rst

### Specify a TCP Port

Only a single process can listen for connections on a network
interface at a time. If you run multiple `~bin.mongod` processes
on a single machine, or have other processes that must use this port,
you must assign each a different port to listen on for client
connections.

To specify a port to `~bin.mongod`, use the :option:`--port
<mongod --port>` option on the command line. The following command
starts `~bin.mongod` listening on port ``12345``:

```bash
mongod --port 12345
```

Use the default port number when possible, to avoid confusion.

### Start ``mongod`` as a Daemon

To run a `~bin.mongod` process as a daemon (i.e. :setting:`~processManagement.fork`),
*and* write its output to a log file, use the :option:`--fork
<mongod --fork>` and :option:`--logpath <mongod --logpath>`
options. You must create the log directory; however, `~bin.mongod`
creates the log file if it does not exist.

The following command starts `~bin.mongod` as a daemon and records log
output to ``/var/log/mongodb/mongod.log``.

```bash
mongod --fork --logpath /var/log/mongodb/mongod.log
```

### Additional Configuration Options

For an overview of common configurations and deployments
for common use cases, see
`/administration/configuration`.

.. _terminate-mongod-processes:

## Stop ``mongod`` Processes

In a clean shutdown a `~bin.mongod` completes all pending
operations, flushes all data to data files, and closes all data
files. Other shutdowns are *unclean* and can compromise the validity of the
data files.

.. COMMENT add the following to the last sentence when the paragraph
   when maintain-valid-data-files is published.

   and may lead to corruption. See
   `/tutorial/maintain-valid-data-files` for more information.

To ensure a clean shutdown, always shutdown `~bin.mongod`
instances using one of the following methods:

### Use ``shutdownServer()``

Shut down the `~bin.mongod` from `~bin.mongosh` using
the `db.shutdownServer()` method as follows:

```javascript
use admin
db.shutdownServer()
```

Calling the same method from a :term:`init script` accomplishes the same result.

For systems with :setting:`~security.authorization` enabled, users may only issue
`db.shutdownServer()` when authenticated to the ``admin``
database or via the localhost interface on systems without
authentication enabled.

### Use ``--shutdown``

Supported on Linux only. From the command line, shut down the 
`~bin.mongod` using the :option:`--shutdown <mongod --shutdown>`
option:

```bash
mongod --shutdown
```

### Use ``CTRL-C``

When running the `~bin.mongod` instance in interactive mode
(i.e. without :option:`--fork <mongod --fork>`), issue ``Control-C``
to perform a clean shutdown.

### Use ``kill``

Supported on Linux and macOS only. From the command line, shut down a 
specific `~bin.mongod` instance using one of the following 
commands:

```none
kill <mongod process ID>
kill -2 <mongod process ID>
```

.. _kill-sigterm:

### ``SIGTERM`` and Replica Sets

If a replica set primary receives a ``SIGTERM``, the primary attempts 
to step down before shutting down. 

- If the step down succeeds, the instance does not vote in the ensuing
  election of the new primary, and continues its shutdown.

- If the step down fails, the instance continues its shutdown.

### ``SIGKILL``

> **Note:** 

   Never use ``kill -9`` (i.e. ``SIGKILL``) to terminate a mongod instance.

## Troubleshoot ``mongod`` Processes

.. _sigusr2-diagnostic-backtrace:

### Generate a Backtrace

For MongoDB instances running on Linux:

- When the `~bin.mongod` and `~bin.mongos` processes
  receive a ``SIGUSR2`` signal, backtrace details are added to the logs
  for each process thread.

- Backtrace details show the function calls for the process, which can
  be used for diagnostics and provided to MongoDB Support if required.

The backtrace functionality is available for these architectures:

- ``x86_64``
- ``arm64`` (starting in MongoDB 5.0.10, and 6.0)

> **Note:** 

   Issue the SIGUSR2 signal only to a non-responsive mongod process.
   Issuing this signal to a healthy mongod process can cause the
   process to become deadlocked and require a restart.

To issue a ``SIGUSR2`` signal to a running `~bin.mongod`
process, use the following command:

```none
kill -SIGUSR2 <mongod process ID>
```

The resulting backtrace data is written to the `~bin.mongod`
logfile as configured with :option:`--logpath <mongod --logpath>`.

.. _stop-replica-set:

## Stop a Replica Set

### Procedure

If the `~bin.mongod` is the :term:`primary` in a :term:`replica
set`, the shutdown process for this `~bin.mongod` instance has
the following steps:

#. Check how up-to-date the :term:`secondaries <secondary>` are.

#. If no secondary is within 10 seconds of the primary,
   `~bin.mongod` will return a message that it will not shut down.
   You can pass the `shutdown` command a ``timeoutSecs``
   argument to wait for a secondary to catch up.

#. If there is a secondary within 10 seconds of the primary, the primary
   will step down and wait for the secondary to catch up.

#. After 60 seconds or once the secondary has caught up, the primary
   will shut down.

### Force Replica Set Shutdown

If there is no up-to-date secondary and you want the primary to shut
down, issue the `shutdown` command with the ``force``
argument, as in the following `~bin.mongosh` operation:

```javascript
db.adminCommand({shutdown : 1, force : true})
```

To keep checking the secondaries for a specified number of seconds if
none are immediately up-to-date, issue `shutdown` with the
``timeoutSecs`` argument. MongoDB will keep checking the secondaries for
the specified number of seconds if none are immediately up-to-date. If
any of the secondaries catch up within the allotted time, the primary
will shut down. If no secondaries catch up, it will not shut down.

The following command issues `shutdown` with ``timeoutSecs``
set to ``5``:

```javascript
db.adminCommand({shutdown : 1, timeoutSecs : 5})
```

Alternately you can use the ``timeoutSecs`` argument with the
`db.shutdownServer()` method:

```javascript
db.shutdownServer({timeoutSecs : 5})
```
