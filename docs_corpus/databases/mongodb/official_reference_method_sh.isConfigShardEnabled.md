==========================================

# sh.isConfigShardEnabled() (mongosh method)

## Definition

.. method:: sh.isConfigShardEnabled()

The ``sh.isConfigShardEnabled()`` method returns whether
a cluster has a `config shard`.
If it does, then ``sh.isConfigShardEnabled()`` also
returns the config shard's host and tag
information.

## Syntax

``sh.isConfigShardEnabled()`` has the following 
syntax:

```javascript
sh.isConfigShardEnabled()
```

## Behavior

``sh.isConfigShardEnabled()`` returns a document
that contains the following fields:

```javascript
{
   enabled: <boolean>,
   host: <string>,
   tags: [<string>]
}
```

       

   * - ``tags``
     - array of strings
     - List of :term:`zones <zone>` to which the shard belongs.

## Example

The following example shows how to run 
``sh.isConfigShardEnabled()``. 
It shows the output when you run the method on
a cluster that has a config shard, but this shard
does not have any associated tags:

```javascript
.. input:: 
   :language: javascript

   sh.isConfigShardEnabled()

.. output::
   :visible: true
   :language: javascript

   { enabled: true, host: 'shard3/localhost:27017' }
```

The following example shows the output if you
run ``sh.isConfigShardEnabled()`` on a cluster
that has a config shard with associated tags:

```javascript
{ 
  enabled: true, 
  host: 'shard3/localhost:27017',
  tags: ['tag1', 'tag2'] 
}
```
