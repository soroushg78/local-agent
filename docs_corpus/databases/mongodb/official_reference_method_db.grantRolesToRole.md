======================================

# db.grantRolesToRole() (mongosh method)

## Definition

.. method:: db.grantRolesToRole(rolename, roles, writeConcern)

   Grants roles to a `user-defined role`.

   .. |dbcommand| replace:: `grantRolesToRole` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.grantRolesToRole()` method uses the following syntax:

   .. code-block:: javascript

      db.grantRolesToRole( "<rolename>", [ <roles> ], { <writeConcern> } )

   The `db.grantRolesToRole()` method takes the following
   arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``rolename``
        - string
        - The name of the role to which to grant sub roles.
      * - ``roles``
        - array
        - An array of roles from which to inherit.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. |local-cmd-name| replace:: `db.grantRolesToRole()`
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

.. |command| replace:: `db.grantRolesToRole()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

### Scope

A role can inherit privileges from other roles in its database. A role
created on the ``admin`` database can inherit privileges from roles in
any database.

## Required Access

You must have the :authaction:`grantRole` :ref:`action
<security-user-actions>` on a database to grant a role on that database.

## Example

.. TODO Update this example

The following `db.grantRolesToRole()` operation updates the
``productsReaderWriter`` role in the ``products`` database to :ref:`inherit
<inheritance>` the `privileges` of ``productsReader`` role:

```javascript
use products
db.grantRolesToRole(
    "productsReaderWriter",
    [ "productsReader" ],
    { w: "majority" , wtimeout: 5000 }
)
```
