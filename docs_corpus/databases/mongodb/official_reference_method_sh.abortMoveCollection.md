==========================================

# sh.abortMoveCollection() (mongosh method)

## Definition

.. method:: sh.abortMoveCollection(namespace)

   .. include:: /includes/command/abortMoveCollection.rst

   This method must run on the ``admin`` database.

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
sh.abortMoveCollection( "<namespace>.<collection>" )
```

## Parameters

## Examples

The following example stops the in-progress move of the 
``sales.us_accounts`` collection to a new shard.

```javascript
sh.abortMoveCollection( "sales.us_accounts" )
```

## Learn More

- `abortMoveCollection`
- `task-stop-moving-a-collection`
