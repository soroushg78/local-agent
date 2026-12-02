=======================================

# db.setProfilingLevel() (mongosh method)

.. |binary| replace:: `~bin.mongod` or `~bin.mongos`

## Definition

.. method:: db.setProfilingLevel(level, options)

   .. versionchanged:: 5.0

   For a `~bin.mongod` instance, the method enables, disables,
   or configures the `/tutorial/manage-the-database-profiler`. The
   profiler captures and records data on the performance of write
   operations, cursors, and database commands on a running
   `~bin.mongod` instance. If the profiler is disabled, the
   method configures how slow operations are logged to the diagnostic
   log.

   .. note::

      Changes made to the profiling level with ``db.setProfilingLevel()``
      do *not* persist.  When the server restarts, it reverts to ``0``
      (the default), or the value set by either the 
      :setting:`operationProfiling.mode` setting or the 
      :option:`--profile` command-line option.

   If the `database profiler level` is
   ``1`` or ``2`` (specifically, the :doc:`database profiler
   </tutorial/manage-the-database-profiler/>` is enabled), the
   `slowms` and
   `sampleRate` affect
   the behavior of both the profiler and the :option:`diagnostic log
   <mongod --logpath>`.

   If the `database profiler level` is
   ``0`` (specifically, :doc:`database profiler
   </tutorial/manage-the-database-profiler/>` is disabled), the
   `slowms` and
   `sampleRate`, affect
   only the diagnostic log.
   
   With `~bin.mongos` instances, the
   method sets the ``slowms``, ``sampleRate`` and ``filter``
   configuration settings, which configure how operations get written to
   the diagnostic log. You cannot enable the
   `/tutorial/manage-the-database-profiler` on a
   `~bin.mongos` instance because ``mongos`` does not have any
   collections that the profiler can write to. The ``profile`` level
   must be ``0`` for a `~bin.mongos` instance.

   You can specify a `filter` on both 
   `~bin.mongod` and `~bin.mongos` instances to control which 
   operations are logged by the profiler. When you specify a ``filter`` for the
   profiler, the `slowms`, and
   `sampleRate` options
   are not used for profiling and slow-query log lines.

   `db.setProfilingLevel()` provides a wrapper around the
   `profile` command.

   .. include:: /includes/log-changes-to-database-profiler.rst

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

## Syntax

The `db.setProfilingLevel()` method has the following form:

```javascript
db.setProfilingLevel(<level>, <options>)
```

## Parameters

## Returns

The method returns a document that contains the **previous** values of
the settings.

Where:

- ``was`` is the **previous** `level`
  setting.

- ``slowms`` is the **previous** :ref:`slowms
  <set-profiling-level-options-slowms>` setting.

- ``sampleRate`` is the **previous** :ref:`sampleRate
  <set-profiling-level-options-sampleRate>` setting.

- ``filter`` is the **previous** :ref:`filter
  <set-profiling-level-options-filter>` setting.

- ``note`` is a string explaining the behavior of ``filter``. This field
  only appears in the output when ``filter`` is also present.

> **Note:** 

   The ``filter`` and ``note`` fields only appear in the output if
   they were present in the previous :ref:`level
   <set-profiling-level-level>` setting.

To view the current profiling level, see `db.getProfilingStatus()`.

## Behavior

> **Note:** 

   Profiling can degrade performance and expose unencrypted query data in the
   system log. Carefully consider any performance and security implications
   before configuring and enabling the profiler on a production deployment.

   See `database-profiling-overhead` for more information on
   potential performance degradation.

## Examples

### Enable Profiler and Set Slow Operation Threshold and Sample Rate

The following example sets for a `~bin.mongod` instance:

- the `profiling level` to ``1``,

- the slow operation threshold :ref:`slowms
  <set-profiling-level-options-slowms>` to ``20`` milliseconds, and
  
- the `sampleRate` to
  ``0.42``.

```javascript
db.setProfilingLevel(1, { slowms: 20, sampleRate: 0.42 })
```

The operation returns a document with the **previous** values for the
settings.

To view the current profiling level, see
`db.getProfilingStatus()`.

### Disable Profiler and Set Slow Operation Threshold and Sample Rate

The following example sets for a `~bin.mongod` or
`~bin.mongos` instance:

- the `profiling level` to ``0``,

- the slow operation threshold :ref:`slowms
  <set-profiling-level-options-slowms>` to ``20`` milliseconds, and

- the `sampleRate` to
  ``0.42``.

```javascript
db.setProfilingLevel(0, { slowms: 20, sampleRate: 0.42 })
```

The operation returns a document with the **previous** values for the
settings.

To view the current profiling level, see
`db.getProfilingStatus()`.

.. _profiler-filter-example:

### Set a Filter to Determine Profiled Operations

The following example sets for a `~bin.mongod` instance:

- the `profiling level` to ``1``,

- a `filter` of
  ``{ op: "query", millis: { $gt: 2000 } }``, which causes the profiler
  to only record ``query`` operations that took longer than 2 seconds.

  db.setProfilingLevel( 1, { filter: { op: "query", millis: { $gt: 2000 } } } )

The operation returns a document with the **previous** values for the
settings.

To view the current profiling level, see
`db.getProfilingStatus()`.

### Set a Filter Without Enabling the Profiler

You can set a ``filter`` without enabling the database profiler. The
following example uses a filter with a :ref:`profiling level
<set-profiling-level-level>` of ``0``.

```javascript
db.setProfilingLevel( 0, { filter: { op: "query", millis: { $gt: 2000 } } } )
```

Because the profiling level is ``0``, the profiler is disabled and
does not record matching operations to the profiler collection. The
filter still applies to the diagnostic log.

The operation returns a document with the **previous** values for the
settings.

To view the current profiling level, see
`db.getProfilingStatus()`.

### Unset a Filter

To clear a profile filter, run ``db.setProfilingLevel()`` with the
``filter: "unset"`` option.

```javascript
db.setProfilingLevel( 1, { filter: "unset" } )
```

The operation returns a document with the **previous** values for the
settings.

To view the current profiling level, see
`db.getProfilingStatus()`.
