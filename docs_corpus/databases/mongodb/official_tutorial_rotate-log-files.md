================

# Rotate Log Files

## Overview

When used with the ``--logpath`` option or :setting:`systemLog.path`
setting, `~bin.mongod` and `~bin.mongos` instances
report a live account of all activity and operations to a log file. 
When reporting activity data to a log file, by default, MongoDB only
rotates logs in response to the `logRotate` command, or when
the `~bin.mongod` or `~bin.mongos` process receives a
``SIGUSR1`` signal from the operating system. Both server logs and
`audit logs` may be rotated with the
`logRotate` command, either together or independently.

MongoDB's standard log rotation approach archives the current
log file and starts a new one. To do this, the `~bin.mongod` or
`~bin.mongos` instance renames the current log file by appending
a UTC timestamp to the filename, in :term:`ISODate` format. It then
opens a new log file, closes the old log file, and sends all new log
entries to the new log file.

You can also configure MongoDB to support the Linux/Unix ``logrotate``
utility by setting :setting:`systemLog.logRotate` or
``--logRotate`` to ``reopen``. With ``reopen``, `~bin.mongod`
or `~bin.mongos` closes the log file, and
then reopens a log file with the same name, expecting that another
process renamed the file prior to rotation.

Finally, you can configure `~bin.mongod` to send log data to the
``syslog`` using the :option:`--syslog <mongod --syslog>` option. In
this case, you can take advantage of alternate log rotation tools.

> **Note:** 

   `logRotate` isn't a replicated command. You must connect 
   to each instance of a replica set and run `logRotate` 
   to rotate the logs for replica set members.

To rotate the log files, you must perform one of these steps:

- Send a ``SIGUSR1`` signal to the `~bin.mongod` or
  `~bin.mongos` process.

- Run the MongoDB `logRotate` command.

- Run the Linux/Unix ``logrotate`` utility.

See the examples later on this page.

.. seealso::

   For information on logging, see the
   `monitoring-standard-loggging` section.

## Default Log Rotation Behavior

By default, MongoDB uses the
``--logRotate rename`` behavior. 
With ``rename``, `~bin.mongod` or
`~bin.mongos` renames the current log file by appending a UTC 
timestamp to the filename, opens a new log file, closes the old log
file, and sends all new log entries to the new log file.

## Log Rotation with ``--logRotate reopen``

Log rotation with ``--logRotate reopen`` closes and opens
the log file following the typical Linux/Unix log rotate behavior.

## Syslog Log Rotation

With syslog log rotation, `~bin.mongod` sends log data to the
syslog rather than writing it to a file.

MongoDB includes the `component` in its log 
messages to ``syslog``.

## Forcing a Log Rotation with ``SIGUSR1``

For Linux and Unix-based systems, you can use the ``SIGUSR1`` signal
to rotate the logs for a single process.

For example, if a running `~bin.mongod` instance has a
process ID (PID) of ``2200``, the following command rotates the log
file for that instance on Linux:

```bash
kill -SIGUSR1 2200
```
