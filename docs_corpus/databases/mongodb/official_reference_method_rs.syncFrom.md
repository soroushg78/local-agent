==============================

# rs.syncFrom() (mongosh method)

## Definition

.. method:: rs.syncFrom()

   Temporarily overrides the default sync target for the current member. 

   .. |dbcommand| replace:: `replSetFreeze` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   Specify the name of the member you
   want to replicate from in the form of ``[hostname]:[port]``.

## Compatibility

This method is available in deployments hosted in the following environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Behavior

## Example

To use the `rs.syncFrom()` helper in `~bin.mongosh`:

```javascript
rs.syncFrom("myHost:27017");
```

.. seealso::

   `replSetSyncFrom`
