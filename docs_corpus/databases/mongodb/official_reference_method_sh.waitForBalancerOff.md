========================================

# sh.waitForBalancerOff() (mongosh method)

## Definition

.. method:: sh.waitForBalancerOff(timeout, interval)

   Internal method that waits until the balancer is not running.

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``timeout``
   
        - integer
   
        - Milliseconds to wait.
          
          
   
      * - ``interval``
   
        - integer
   
        - Milliseconds to sleep.

.. seealso::

   - `sh.enableBalancing()`
   - `sh.disableBalancing()`
   - `sh.getBalancerState()`
   - `sh.isBalancerRunning()`
   - `sh.setBalancerState()`
   - `sh.startBalancer()`
   - `sh.stopBalancer()`
   - `sh.waitForBalancer()`

## Compatibility

This method is available in deployments hosted in the following environments: 

> **Note:** 

   This command is not supported in {+atlas+} clusters.
   For information on Atlas support for all commands, 
   see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
