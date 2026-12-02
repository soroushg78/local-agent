==================================

# db.dropAllRoles() (mongosh method)

## Definition

.. method:: db.dropAllRoles( writeConcern )

   Deletes all `user-defined` roles on the
   database where you run the method.

   .. warning::

      The `db.dropAllRoles()` method removes *all*
      `user-defined` roles from the database.

   .. |dbcommand| replace:: `dropAllRolesFromDatabase` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.dropAllRoles()` method takes the following argument:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Field
        - Type
        - Description
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. COMMENT I added the returns here because in the example for this
      method, you have what the method returns.  But we don't specify
      what is returned for the other user/role mgmt methods.

   :returns:
      The number of `user-defined` roles dropped.

   .. |local-cmd-name| replace:: `db.dropAllRoles()`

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

### Replica set

.. |command| replace:: `db.dropAllRoles()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`dropRole` :ref:`action
<security-user-actions>` on a database to drop a role from that database.

## Example

The following operations drop all :ref:`user-defined
<user-defined-roles>` roles from the ``products`` database and uses a
`write concern` of ``majority``.

```javascript
use products
db.dropAllRoles( { w: "majority" } )
```

The method returns the number of roles dropped:

```javascript
4
```
