============================================

# sh.abortReshardCollection() (mongosh method)

## Definition

.. method:: sh.abortReshardCollection(namespace)

   .. versionadded:: 5.0

   During a `resharding operation`, you can
   abort the operation with the `sh.abortReshardCollection()`
   method.

   You can abort a `resharding operation` at
   any point until the :ref:`commit phase
   <resharding-commit-phase-method>`. If the
   `resharding operation` has reached the
   `commit phase` before you run
   the `sh.abortReshardCollection()` method, the method returns
   an error.

   .. |dbcommand| replace:: `abortReshardCollection` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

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

The `sh.abortReshardCollection()` method has the following syntax:

```javascript
sh.abortReshardCollection( <namespace> )
```

### Parameter

The `sh.abortReshardCollection()` method takes the following
parameter:

## Example

### Abort a Resharding Operation

The following example aborts a running :ref:`resharding operation
<sharding-resharding>` on the ``sales.orders`` collection:

```javascript
sh.abortReshardCollection("sales.orders")
```

.. seealso::

   `sharding-resharding`
