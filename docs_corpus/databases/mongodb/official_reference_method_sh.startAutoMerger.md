=====================================

# sh.startAutoMerger() (mongosh method)

## Definition

.. method:: sh.startAutoMerger()

.. versionadded:: 7.0

Enables the `{+auto-merge-upper+}`.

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

```javascript
sh.startAutoMerger()
```

## Behavior

To set the time intervals for automatic chunk merges, use these
parameters:

- :parameter:`autoMergerIntervalSecs`
- :parameter:`autoMergerThrottlingMS`

> **Note:** 

   You can set these parameters on :term:`config servers <config 
   server>` only.

## Example

The following example enables the {+auto-merge-upper+}. Run the example 
from `~bin.mongos`:

```javascript
sh.startAutoMerger()
```

## Learn More

- `automerger-concept`
- `sh.stopAutoMerger()` method
- `sh.enableAutoMerger()` method
- `sh.disableAutoMerger()` method

- `configureCollectionBalancing` command
- `mergeAllChunksOnShard` command
- :parameter:`autoMergerIntervalSecs` parameter
- :parameter:`autoMergerThrottlingMS` parameter
