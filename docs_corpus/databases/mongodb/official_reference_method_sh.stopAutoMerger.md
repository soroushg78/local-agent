====================================

# sh.stopAutoMerger() (mongosh method)

## Definition

.. method:: sh.stopAutoMerger()

.. versionadded:: 7.0

Disables the `{+auto-merge-upper+}`.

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
sh.stopAutoMerger()
```

## Behavior

When the method runs, it stops the {+auto-merge-upper+}. Any in 
progress operations issued by the {+auto-merge-upper+} are completed.

## Example

The following example disables the {+auto-merge-upper+}. Run the example 
from `~bin.mongos`:

```javascript
sh.stopAutoMerger()
```

## Learn More

- `automerger-concept`
- `sh.startAutoMerger()` method
- `sh.enableAutoMerger()` method
- `sh.disableAutoMerger()` method

- `configureCollectionBalancing` command
- `mergeAllChunksOnShard` command
- :parameter:`autoMergerIntervalSecs` parameter
- :parameter:`autoMergerThrottlingMS` parameter
