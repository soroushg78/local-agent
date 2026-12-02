=======================================

# sh.disableAutoMerger() (mongosh method)

## Definition

.. method:: sh.disableAutoMerger(namespace)

.. versionadded:: 7.0

Disables automatic :term:`chunk` merges for a :term:`namespace`.

``sh.disableAutoMerger()`` is a `~bin.mongosh` helper method. It
is effectively the same as running the 
`configureCollectionBalancing` command with the 
``enableAutoMerger`` field set to ``false``.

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
sh.disableAutoMerger( <namespace> )
```

## Method Field

The method takes the following field:

## Behavior

When the method runs, it stops the {+auto-merge-upper+}. Any in 
progress operations issued by the {+auto-merge-upper+} are completed.

## Example

The following example disables automatic chunk merges for
``"testDatabase.myCollection"``. Run the example from
`~bin.mongos`:

```javascript
sh.disableAutoMerger( "testDatabase.myCollection" )
```

## Learn More

- `automerger-concept`
- `sh.startAutoMerger()` method
- `sh.stopAutoMerger()` method
- `sh.enableAutoMerger()` method

- `configureCollectionBalancing` command
- `mergeAllChunksOnShard` command
- :parameter:`autoMergerIntervalSecs` parameter
- :parameter:`autoMergerThrottlingMS` parameter
