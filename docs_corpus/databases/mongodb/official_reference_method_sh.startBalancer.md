===================================

# sh.startBalancer() (mongosh method)

## Definition

.. method:: sh.startBalancer(timeout, interval)

   .. versionchanged:: 7.0
      
   Starts the `balancer` in a sharded cluster.

   .. include:: /includes/start-balancer-automerger.rst

   .. |dbcommand| replace:: `balancerStart` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The method can take the following options:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``timeout``
   
        - integer
   
        - Optional. Time limit for enabling the balancer.
          
          Defaults to 60000 milliseconds.
          
   
      * - ``interval``
   
        - integer
   
        - Optional. The frequency (in milliseconds) at which to check if a balancing
          round has started.
          
  
   You can only run `sh.startBalancer()` on a
   `~bin.mongos` instance. `sh.startBalancer()` errors
   if run on `~bin.mongod` instance.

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

## Behavior

The `~bin.mongosh` shell method `sh.startBalancer()` 
is a wrapper around the `balancerStart` command. 
``sh.startBalancer()`` runs the ``balancerStart`` command in the 
background and returns immediately. 

## Learn More

To learn how to configure the balancer for your cluster, see 
:ref:`<sharded-cluster-balancer>`.

To disable balancing for a specific collection, see 
:ref:`<disable-balancer-on-collection>`. 

To re-enable balancing on a specific collection, see 
:ref:`<enable-balancer-on-collection>`.

- `sh.getBalancerState()`
- `sh.isBalancerRunning()`
- `sh.setBalancerState()`
- `sh.stopBalancer()`
- `sh.waitForBalancer()`
- `sh.waitForBalancerOff()`
