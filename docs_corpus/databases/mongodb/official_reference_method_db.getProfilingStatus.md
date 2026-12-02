========================================

# db.getProfilingStatus() (mongosh method)

.. method:: db.getProfilingStatus()

   :returns: The current `profile` level,
             :setting:`~operationProfiling.slowOpThresholdMs` setting,
             :setting:`~operationProfiling.slowOpInProgressThresholdMs` setting,
             and :setting:`~operationProfiling.slowOpSampleRate` setting.

             You can set a ``filter`` to control which operations are logged by 
             the profiler. When set, any configured filters are also returned by
             `db.getProfilingStatus()`, along with a ``note``
             explaining filter behavior.
 
             You can set the profiling filter with either:
             
             - the `db.setProfilingLevel()` shell method, or

             - the :setting:`operationProfiling.filter` configuration file option.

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
