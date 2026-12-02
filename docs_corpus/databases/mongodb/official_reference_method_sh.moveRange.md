.. _sh-moveRange:

# sh.moveRange() (mongosh method)

## Definition

.. method:: sh.moveRange(namespace, toShard, min, max)

   .. versionadded:: 6.0

   Moves :term:`ranges <range>` between :term:`shards <shard>`.

   .. |dbcommand| replace:: `moveRange` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

## Compatibility

This command is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

```none
sh.moveRange(namespace, toShard, min, max)
```

The ``sh.moveRange()`` method takes the following parameters:

## Example

The following example uses a collection with:

- Shard key ``postal``, representing a postal code. 

- A range with the boundaries ``70007`` and ``70124``.

To move the postal range to ``shard02``, run the following
method:

```javascript
.. input::
   :language: javascript

   sh.moveRange(
      "contacts.addresses", "shard02", 
      { postal: 70007 },
      { postal: 70124 }
   )

.. output::
   :language: javascript

   {
     ok: 1,
     '$clusterTime': {
       clusterTime: Timestamp({ t: 1742507819, i: 42 }),
       signature: {
         hash: Binary.createFromBase64('AAAAAAAAAAAAAAAAAAAAAAAAAAA=', 0),
         keyId: Long('0')
       }
     },
     operationTime: Timestamp({ t: 1742507819, i: 42 })
   }
```
