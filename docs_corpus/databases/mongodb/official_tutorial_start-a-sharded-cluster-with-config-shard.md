.. _start-a-sharded-cluster-with-config-shard:

# Start a Sharded Cluster with a Config Shard

Starting in MongoDB 8.0, you can configure a config server to store your 
application data in addition to the usual sharded cluster metadata. A 
`mongod` node that provides both config server and shard server 
functionality is called a config shard. A ``mongod`` node that runs as a 
standalone :option:`--configsvr` without shard server functionality 
is called a dedicated :ref:`config server 
<sharded-cluster-config-server>`.

## About this Task

You can consider using a config shard if your cluster has three or fewer 
shards.

For details, see `Config Shard Use Cases`.

### Compatibility

You can perform this task on deployments hosted in the following
environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This task is not available on the {+atlas+} Free or Flex Tiers.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

..
   Access Control

   TBD. Checking in with Tech re Access Control: https://docs.google.com/document/d/1Q2R01EArSVZ86pilDnjFJNrgRZVNjQ77dGN99oGk1Gk/edit

## Steps

.. procedure::
   :style: normal

   .. step:: Create the Config Server Replica Set.
   
      For a production deployment, deploy a config server replica set with at
      least three members. 
      
      .. note::
      
         The config server replica set must not use the same name as any of
         the shard replica sets.
      
      For this tutorial, the config server replica set members are associated
      with the following hosts:
      
      .. list-table::
         :header-rows: 1
      
         * - Config Server Replica Set Member
           - Hostname
      
         * - Member 0
           - ``cfg1.example.net``
      
         * - Member 1
           - ``cfg2.example.net``
      
         * - Member 2
           - ``cfg3.example.net``
      
      .. include:: /includes/steps-deploy-sharded-cluster-config-server-noauth.rst
      
   .. step:: Start a mongos for the Sharded Cluster.
         
      Start a `~bin.mongos` using either a configuration file or a
      command line parameter to specify the config servers.
      
      .. tabs::
      
         .. tab:: Configuration File
            :tabid: config-file
      
            If using a configuration file, set the
            :setting:`sharding.configDB` to the config server replica set
            name and at least one member of the replica set in
            ``<replSetName>/<host:port>`` format.
      
            .. include:: /includes/warning-bind-ip-security-considerations.rst
      
            .. code-block:: yaml
      
               sharding:
                 configDB: <configReplSetName>/cfg1.example.net:27019,cfg2.example.net:27019
               net:
                 bindIp: localhost,<hostname(s)|ip address(es)>
      
            Start the `~bin.mongos` specifying the ``--config``
            option and the path to the configuration file.
      
            .. code-block:: bash
      
               mongos --config <path-to-config>
      
            For more information on the configuration file, see 
            `configuration options`.
      
         .. tab:: Command Line
            :tabid: command-line
      
            If using command line parameters start the `~bin.mongos`
            and specify the ``--configdb``,  ``--bind_ip``, and other
            options as appropriate to your deployment. For example:
      
            .. include:: /includes/warning-bind-ip-security-considerations.rst
      
            .. code-block:: bash
      
               mongos --configdb <configReplSetName>/cfg1.example.net:27019,cfg2.example.net:27019,cfg3.example.net:27019 --bind_ip localhost,<hostname(s)|ip address(es)>
      
            Include any other options as appropriate for your deployment.
     
      At this point, your sharded cluster consists of the
      ``mongos`` and the config servers.  You can now connect to
      the sharded cluster using ``mongosh``.

   .. step:: Connect to the Sharded Cluster.
   
      Connect ``mongosh`` to the ``mongos``. Specify the ``host`` and 
      ``port`` on which the ``mongos`` is running:
      
      .. code-block:: bash
      
         mongosh --host <hostname> --port <port>

   .. step:: Transition from a Dedicated Config Server to a Config Shard.

      This example configures a dedicated config server to run as a 
      config shard:

      .. code-block:: javascript

         db.adminCommand( {
            transitionFromDedicatedConfigServer: 1
         } )

   .. step:: Confirm Cluster uses a Config Shard

      To confirm that the sharded cluster now uses the config shard,
      run the `serverStatus` command to check that the
      :serverstatus:`~shardingStatistics.configServerInShardCache`
      status returns ``true``: 

      .. io-code-block::
         :copyable: true

         .. input::
            :language: javascript

            db.adminCommand( {
               serverStatus: 1,
            } ).shardingStatistics.configServerInShardCache

         .. output::
            :language: javascript

            true

## Learn More

- `config-shard-concept`
- `addShard`
- `transitionFromDedicatedConfigServer`
