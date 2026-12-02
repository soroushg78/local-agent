==============================

# db.dropRole() (mongosh method)

## Definition

.. method:: db.dropRole( rolename, writeConcern )

   Deletes a `user-defined` role from the
   database on which you run the method.

   .. |dbcommand| replace:: `dropRole` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.dropRole()` method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``rolename``
        - string
        - The name of the `user-defined role` to remove
          from the database.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. |local-cmd-name| replace:: `db.dropRole()`

## Compatibility

This method is available in deployments hosted in the following
environments:

> **Note:** 

   This command is not supported in {+atlas+} clusters.
   For information on Atlas support for all commands, 
   see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Behavior

### Authentication

When a role is dropped on a :program:`mongod`, previously authenticated users 
remain logged in to the database but immediately lose the role's privileges.

When a role is dropped on a :program:`mongos`, previously authenticated users 
remain logged in to the database but lose the role's privileges when the cache 
refreshes. The cache refreshes automatically after the time specified with the
:parameter:`userCacheInvalidationIntervalSecs` parameter or manually when 
you run the `invalidateUserCache` command.

### Replica Set

.. |command| replace:: `db.dropRole()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`dropRole` :ref:`action
<security-user-actions>` on a database to drop a role from that database.

## Example

The following operations remove the ``readPrices`` role from the
``products`` database:

```javascript
use products
db.dropRole( "readPrices", { w: "majority" } )
```
