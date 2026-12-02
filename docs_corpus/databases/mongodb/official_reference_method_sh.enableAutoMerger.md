======================================

# sh.enableAutoMerger() (mongosh method)

## Definition

.. method:: sh.enableAutoMerger(namespace)

.. versionadded:: 7.0

Enables automatic :term:`chunk` merges for a :term:`namespace`.

``sh.enableAutoMerger()`` is a `~bin.mongosh` helper method. It
is effectively the same as running the 
`configureCollectionBalancing` command with the 
``enableAutoMerger`` field set to ``true``.

.. |dbcommand| replace:: `configureCollectionBalancing` command

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for database commands or language-specific drivers,
   such as Node.js. 

   For the database command, see the |dbcommand|.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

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
sh.enableAutoMerger( <namespace> )
```

## Method Field

The method takes the following field:

## Behavior

To set the time intervals for automatic chunk merges, use these
parameters:

- :parameter:`autoMergerIntervalSecs`
- :parameter:`autoMergerThrottlingMS`

> **Note:** 

   You can set these parameters on :term:`config servers <config 
   server>` only.

## Example

The following example enables automatic chunk merges for
``"testDatabase.myCollection"``. Run the example from
`~bin.mongos`:

```javascript
sh.enableAutoMerger( "testDatabase.myCollection" )
```

## Learn More

- `automerger-concept`
- `sh.disableAutoMerger()` method
- `sh.startAutoMerger()` method
- `sh.stopAutoMerger()` method

- `configureCollectionBalancing` command
- `mergeAllChunksOnShard` command
- :parameter:`autoMergerIntervalSecs` parameter
- :parameter:`autoMergerThrottlingMS` parameter
