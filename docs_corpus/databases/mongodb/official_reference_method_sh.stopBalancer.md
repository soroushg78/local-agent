==================================

# sh.stopBalancer() (mongosh method)

## Definition

.. method:: sh.stopBalancer(timeout, interval)

   .. versionchanged:: 7.0

   Disables the balancer in a sharded cluster.

   .. include:: /includes/stop-balancer-automerger.rst

   .. |dbcommand| replace:: `balancerStop` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The method can take the following options:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 60
   
      * - Parameter
   
        - Type

        - Description
   
      * - ``timeout``
   
        - integer

        - Optional. Time limit for disabling the balancer.
          
          Defaults to 60000 milliseconds.
          
      * - ``interval``
   
        - integer

        - Optional. The interval (in milliseconds) at which to check if
          the balancing round has stopped.
          
   If you omit both options, MongoDB disables the balancer indefinitely.

   .. important::
   
      .. include:: /includes/sharding/disable-balancer-warning.rst

   You can only run `sh.stopBalancer()` on a
   `~bin.mongos` instance. `sh.stopBalancer()` errors
   if run on `~bin.mongod` instance.

   The `~bin.mongosh` shell method is a wrapper around the
   `balancerStop` command.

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

If a balancing round is in progress, the operation waits for balancing
to complete.
   

## Learn More

- `sh.enableBalancing()`
- `sh.disableBalancing()`
- `sh.getBalancerState()`
- `sh.isBalancerRunning()`
- `sh.setBalancerState()`
- `sh.startBalancer()`
- `sh.waitForBalancer()`
- `sh.waitForBalancerOff()`
