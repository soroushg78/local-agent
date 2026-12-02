=============================================

# sh.commitReshardCollection() (mongosh method)

## Definition

.. method:: sh.commitReshardCollection(namespace)

   .. versionadded:: 5.0

   .. |method-or-command| replace:: ``sh.commitReshardCollection()``
   .. include:: /includes/fact-reshard-block-writes-duration.rst

   .. |dbcommand| replace:: `commitReshardCollection` command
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

The `sh.commitReshardCollection()` method has the following
syntax:

```javascript
sh.commitReshardCollection( <namespace> )
```

### Parameter

The `sh.commitReshardCollection()` method takes the following
parameter:

## Example

### Commit a Resharding Operation

The following command forces the :ref:`resharding operation
<sharding-resharding>` on the ``sales.orders`` to block writes and
complete:

```javascript
sh.commitReshardCollection("sales.orders")
```

.. seealso::

   `sharding-resharding`
