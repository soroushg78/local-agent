.. _convert-replica-set-to-embedded-config-server:

# Convert Replica Set to an Embedded Config Shard

Starting in MongoDB 8.0, you can configure a config server to
store your application data in addition to the usual
:term:`sharded cluster` metadata. A config server that stores
application data is called a :ref:`config shard
<config-shard-concept>` or embedded config server. 

Converting your replica set into a sharded cluster with an
embedded config shard can reduce:

- The number of nodes required in your deployment.

- Complexity for maintaining one-shard clusters. 

## About this Task

Starting in MongoDB 8.3, you can convert a replica set directly
into a sharded cluster with an embedded config shard.

Previous releases require you to first convert the replica set
into a sharded cluster with a dedicated config server replica
set, then convert that into one with an embedded config shard.

### Access Control

If access control is enabled, the
`transitionFromDedicatedConfigServer` command
requires the :authaction:`transitionFromDedicatedConfigServer`
authorization action for the `cluster`.

The :authrole:`clusterManager` role has the
``transitionFromDedicatedConfigServer`` authorization action and
can be assigned to a user.

## Before You Begin

Starting in MongoDB 8.3, replica sets that were previously
sharded clusters cannot be converted back into sharded clusters.

The conversion of a sharded cluster into a replica set preserves
sharding metadata from its prior deployment, including a shard
identity document, which blocks it from again becoming a sharded
cluster. If you attempt a self-managed conversion back into a
sharded cluster, MongoDB returns an error.

To convert such replica sets into sharded clusters, contact
`technical-support`.

## Steps

The following example converts a self-managed replica set to a
config shard that contains a pre-existing user data from the
replica set.

.. procedure::
   :style: normal

   .. step:: Put the replica set in maintenance mode.

      Perform a rolling restart on the replica set. Start each
      node as a config server in maintenance mode:

      a. Stop each node, beginning with the secondaries.
         To shut down a server, use the
         `db.shutdownServer` method.

         .. code-block:: javascript

            db.shutdownServer()

      #. Restart the node as a config shard in maintenance mode.

         .. code-block:: sh

            mongod --config /etc/mongodb.conf --configsvr \
               --replicaSetConfigShardMaintenanceMode \

         :option:`--configsvr`
            Starts the :program:`mongod` instance as a config
            server.

         :option:`--replicaSetConfigShardMaintenanceMode`
            Enables the config shard maintenance mode, which
            disables some startup checks and allows you to
            convert a server into an embedded config shard.

      #. Wait for the node to rejoin the replica set before
         restarting the next.

   .. step:: Find the primary node.

      Use the `rs.status` method to identify the new
      primary node. If you have a large replica set, use the
      `db.aggregate` method to narrow your search.

      .. io-code-block::

         .. input::
            :language: javascript

            db.aggregate( [
               { $documents: rs.status().members },
               { $match: { stateStr: "PRIMARY" } },
               { $project: { _id: 1, name: 1 }
            ] )

         .. output::
            :language: javascript

            [ { _id: 3, name: "192.0.2.3:27017" } ]

   .. step:: Convert the primary into a config shard.

      Connect to the primary node and reconfigure it to operate
      as an embedded config shard:

      a. Use the `rs.conf` method to get the current
         configuration and store it in a variable:

         .. code-block:: javascript

            var conf = rs.conf()

      #. Set the ``configsvr`` field:

         .. code-block:: javascript

            conf.configsvr = true

      #. Increment the ``version`` field:

         .. code-block:: javascript

            conf.version += 1

      #. Reconfigure the node:

         .. code-block:: javascript

            rs.reconfig(conf)

      #. Wait for secondaries to replicate the change. You can
         check the status by running an aggregation pipeline on
         the member documents:

         .. io-code-block::

            .. input:: 
               :language: javascript

               db.aggregate( [
                  { $documents: rs.status().members },
                  { $group: {
                     _id: null,
                     allConfigSvr: {
                        $min: { $eq: ["$configsvr", true] } 
                     }
                  } }
               ] )

            .. output::
               :language: javascript

               { _id: null, allConfigSvr: true }

         When ``allConfigSvr`` shows ``true``, it indicates that
         the reconfiguation has propagated to all nodes in the
         cluster.

   .. step:: Restart the cluster.

      Perform a rolling upgrade to restart the replica set as a
      config server:

      a. Stop each node, beginning with the secondaries.
         To shut down a server, use the
         `db.shutdownServer` method.

         .. code-block:: javascript

            db.shutdownServer()

      #. Restart the node as a config server, no longer in
         maintenance mode:

         .. code-block:: console
   
            mongod --config /etc/mongodb.conf --configsvr

   .. step:: Start the router.

      Start the :program:`mongos` router:

      .. code-block:: console

         mongos --config /etc/mongodb.conf

   .. step:: Transition the config server to an embedded config shard.

      Connect to :program:`mongos` and run the
      `transitionFromDedicatedConfigServer` command
      to add the config shard to the cluster.

      .. code-block:: javascript

         db.adminCommand( { transitionFromDedidcatedConfigServer: 1 } )

   .. step:: Point application at router.

      Update your application to connect to the :program:`mongos`
      router instead of the replica set members.

## Learn More

- `config-shard-concept`
- `manual-convert-replica-set-to-sharded-cluster`
- `remove-shards-from-cluster-tutorial`
- `sharding-config-server`
- `transitionFromDedicatedConfigServer`
- `transitionToDedicatedConfigServer`
