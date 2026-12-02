============================================

# sh.abortUnshardCollection() (mongosh method)

## Definition

.. method:: sh.abortUnshardCollection(namespace)
   
   .. include:: /includes/command/abortUnshardCollection.rst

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
sh.abortUnshardCollection( "<database>.<collection>" )
```

## Parameters

## Examples

The following example stops the in-progress unsharding operation of the 
``sales.us_accounts`` collection.

```javascript
sh.abortUnshardCollection( "sales.us_accounts" )
```

## Learn More

- `abortUnshardCollection`
- `stop-unshard-collection-task`
