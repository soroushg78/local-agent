=======================================

# sh.isBalancerRunning() (mongosh method)

## Definition

.. method:: sh.isBalancerRunning()

   Returns a document describing the status of the balancer.

   .. |dbcommand| replace:: `balancerStatus` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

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

## Output Document

The following is an example of a document returned by the command:

```json
{
  mode: 'full',
  inBalancerRound: false,
  numBalancerRounds: Long("1143"),
  ok: 1,
  '$clusterTime': {
     clusterTime: Timestamp({ t: 1639753724, i: 3 }),
     signature: {
        hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
        keyId: Long("0")
     }
  },
  operationTime: Timestamp({ t: 1639753724, i: 3 })
}
```

.. seealso::

   - `sh.enableBalancing()`
   - `sh.disableBalancing()`
   - `sh.getBalancerState()`
   - `sh.setBalancerState()`
   - `sh.startBalancer()`
   - `sh.stopBalancer()`
   - `sh.waitForBalancer()`
   - `sh.waitForBalancerOff()`
