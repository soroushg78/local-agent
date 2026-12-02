======================================

# sh.setBalancerState() (mongosh method)

## Description

.. method:: sh.setBalancerState(state)

   Enables or disables the :term:`balancer`.

   .. include:: /includes/autosplit-no-operation.rst

   In MongoDB versions earlier than 6.0.3,
   `sh.setBalancerState()` also enables auto-splitting if
   enabling the balancer and disables auto-splitting if disabling the
   balancer.

   Use `sh.getBalancerState()` to determine if the balancer is
   currently enabled or disabled and `sh.isBalancerRunning()`
   to check its current state.

   .. |dbcommand| replace:: `balancerStart` and
      `balancerStop` commands
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   .. important::

      You can only run `sh.setBalancerState()` on a
      `~bin.mongos` instance. `sh.setBalancerState()`
      errors if run on `~bin.mongod` instance.

   The `sh.setBalancerState()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``state``
   
        - boolean
   
        - Set this to ``true`` to enable the balancer and ``false`` to
          disable it.

          .. include:: /includes/sharding/disable-balancer-warning.rst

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

## Learn More

- `sh.enableBalancing()`
- `sh.disableBalancing()`
- `sh.getBalancerState()`
- `sh.isBalancerRunning()`
- `sh.startBalancer()`
- `sh.stopBalancer()`
- `sh.waitForBalancer()`
- `sh.waitForBalancerOff()`
