======================================

# sh.getBalancerState() (mongosh method)

.. method:: sh.getBalancerState()

   :returns: boolean

   `sh.getBalancerState()` returns ``true`` when the
   :term:`balancer` is enabled and false if the balancer is
   disabled. This does not reflect the current state of balancing
   operations: use `sh.isBalancerRunning()` to check the
   current state of the balancer.

.. seealso::

   - `sh.enableBalancing()`
   - `sh.disableBalancing()`
   - `sh.isBalancerRunning()`
   - `sh.setBalancerState()`
   - `sh.startBalancer()`
   - `sh.stopBalancer()`
   - `sh.waitForBalancer()`
   - `sh.waitForBalancerOff()`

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
