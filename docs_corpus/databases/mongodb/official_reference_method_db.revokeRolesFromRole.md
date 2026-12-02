=========================================

# db.revokeRolesFromRole() (mongosh method)

## Definition

.. method:: db.revokeRolesFromRole(rolename, roles, writeConcern)

   Removes the specified inherited roles from a role.

   .. |dbcommand| replace:: `revokeRolesFromRole` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.revokeRolesFromRole()` method uses the following syntax:

   .. code-block:: javascript

      db.revokeRolesFromRole( "<rolename>", [ <roles> ], { <writeConcern> } )

   The `db.revokeRolesFromRole()` method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``rolename``
        - string
        - The name of the role from which to revoke roles.
      * - ``roles``
        - array
        - The inherited roles to remove.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. |local-cmd-name| replace:: `db.revokeRolesFromRole()`
   .. include:: /includes/fact-roles-array-contents.rst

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

.. |command| replace:: `db.revokeRolesFromRole()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`revokeRole` :ref:`action
<security-user-actions>` on a database to revoke a role on that database.

## Example

The ``purchaseAgents`` role in the ``emea`` database inherits privileges
from several other roles, as listed in the ``roles`` array:

```javascript
{
   "_id" : "emea.purchaseAgents",
   "role" : "purchaseAgents",
   "db" : "emea",
   "privileges" : [],
   "roles" : [
      {
         "role" : "readOrdersCollection",
         "db" : "emea"
      },
      {
         "role" : "readAccountsCollection",
         "db" : "emea"
      },
      {
         "role" : "writeOrdersCollection",
         "db" : "emea"
      }
   ]
}
```

The following `db.revokeRolesFromRole()` operation on the ``emea``
database removes two roles from the ``purchaseAgents`` role:

```javascript
use emea
db.revokeRolesFromRole( "purchaseAgents",
                        [
                          "writeOrdersCollection",
                          "readOrdersCollection"
                        ],
                        { w: "majority" , wtimeout: 5000 }
                      )
```

The ``purchaseAgents`` role now contains just one role:

```javascript
{
   "_id" : "emea.purchaseAgents",
   "role" : "purchaseAgents",
   "db" : "emea",
   "privileges" : [],
   "roles" : [
      {
         "role" : "readAccountsCollection",
         "db" : "emea"
      }
   ]
}
```
