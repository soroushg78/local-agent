==============================

# sh.addShard() (mongosh method)

## Definition

.. method:: sh.addShard(<url>)

   Adds a shard replica set to a :term:`sharded cluster`. This method
   must be run on a `~bin.mongos` instance.

   .. |dbcommand| replace:: `addShard` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `sh.addShard()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``host``
   
        - string
   
        - The replica set name, hostname, and port of at least one member of
          the shard's replica set. Any additional replica set member hostnames
          must be comma separated. For example:
          
          .. code-block:: bash
          
             <replica_set>/<hostname><:port>,<hostname><:port>, ...
          
          
   

   The `sh.addShard()` method has the following prototype form:

   .. code-block:: javascript

      sh.addShard("<replica_set>/<hostname><:port>")

   .. warning::

      Do not use ``localhost`` for the hostname unless your
      config server
      is also running on ``localhost``.

      .. |mongodb-package| replace:: `~bin.mongos`
      .. include:: /includes/note-deb-and-rpm-default-to-localhost.rst

   .. include:: /includes/extracts/mongos-operations-wc-add-shard.rst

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

## Considerations

### Balancing

When you add a shard to a sharded cluster, you affect the balance of
:term:`chunks <chunk>` among the shards of a cluster for all existing sharded
collections. The balancer will begin migrating chunks so that the
cluster will achieve balance. See `sharding-internals-balancing` for
more information.

### Hidden Members

.. |cmd-name| replace:: `sh.addShard()`

> **Note:** You cannot include a :ref:`hidden member
   <replica-set-hidden-configuration>` in the seed list provided to
   |cmd-name|.

   .. server-9882

### DDL Operations

If you run ``sh.addShard`` while your cluster executes a DDL operation
(operation that modifies a collection such as
`reshardCollection`), ``sh.addShard`` only executes after the
concurrent DDL operation finishes. 

## Example

To add a shard, specify the name of the replica set and
the hostname of at least one member of the replica set, as a seed. If
you specify additional hostnames, all must be members of the same
replica set.

The following example adds a replica set named ``repl0`` and specifies
one member of the replica set:

```javascript
sh.addShard("repl0/mongodb3.example.net:27327")
```
