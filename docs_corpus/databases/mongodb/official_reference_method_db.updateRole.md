================================

# db.updateRole() (mongosh method)

## Definition

.. method:: db.updateRole( rolename, update, writeConcern )

   Updates a `user-defined role`. The
   `db.updateRole()` method must run on the role's database.

   .. |dbcommand| replace:: `updateRole` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   An update to a field **completely replaces** the previous field's values.
   To grant or remove roles or `privileges` without
   replacing all values, use one or more of the following methods:

   - `db.grantRolesToRole()`
   - `db.grantPrivilegesToRole()`
   - `db.revokeRolesFromRole()`
   - `db.revokePrivilegesFromRole()`

   .. warning::

      An update to the ``privileges`` or ``roles`` array completely replaces
      the previous array's values.

   The `db.updateRole()` method uses the following syntax:

   .. code-block:: javascript

      db.updateRole(
          "<rolename>",
          {
            privileges:
                [
                  { resource: { <resource> }, actions: [ "<action>", ... ] },
                  ...
                ],
            roles:
                [
                  { role: "<role>", db: "<database>" } | "<role>",
                  ...
                ],
            authenticationRestrictions:
                [
                  {
                    clientSource: ["<IP>" | "<CIDR range>", ...],
                    serverAddress: ["<IP>", | "<CIDR range>", ...]
                  },
                  ...
                ]
          },
          { <writeConcern> }
      )

   The `db.updateRole()` method accepts the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
        - Description
      * - ``rolename``
        - string
        - The name of the `user-defined role` to update.
      * - ``update``
        - document
        - A document containing the replacement data for the role. This
          data completely replaces the corresponding data for the role.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   The ``update`` document specifies the fields to update and the new
   values. Each field in the ``update`` document is optional, but the
   document must include at least one field. The ``update`` document has the
   following fields:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Field
   
        - Type
   
        - Description
   
      * - ``privileges``
   
        - array
   
        - Optional. Required if you do not specify :data:`~admin.system.roles.roles` array.
          The privileges to grant the role. An update to the ``privileges``
          array overrides the previous array's values. For the syntax for
          specifying a privilege, see the :data:`~admin.system.roles.privileges`
          array.
          
          
   
      * - ``roles``
   
        - array
   
        - Optional. Required if you do not specify :data:`~admin.system.roles.privileges` array.
          The roles from which this role inherits privileges. An update to the
          ``roles`` array overrides the previous array's values.
          
          
   
      * - ``authenticationRestrictions``
   
        - array
   
        - Optional.
          
          .. include:: /includes/fact-auth-restrictions-role-desc.rst
          
          
   

   The `db.updateRole()` method wraps the `updateRole`
   command.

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

### Roles

.. |local-cmd-name| replace:: `db.updateRole()`

.. the including document should define a |local-cmd-name| replacement

In the ``roles`` field, you can specify both
`built-in roles` and :ref:`user-defined
roles <user-defined-roles>`.

To specify a role that exists in the same database where
|local-cmd-name| runs, you can either specify the role with the name of
the role:

```javascript
"readWrite"
```

Or you can specify the role with a document, as in:

```javascript
{ role: "<role>", db: "<database>" }
```

To specify a role that exists in a different database, specify the role
with a document.

### Authentication Restrictions

The ``authenticationRestrictions`` document can contain *only* the
following fields. The server throws an error if the 
``authenticationRestrictions`` document contains an unrecognized field:

> **Note:** 

   If a user inherits multiple roles with incompatible authentication
   restrictions, that user becomes unusable.

   For example, if a user inherits one role in which the
   ``clientSource`` field is ``["198.51.100.0"]`` and another role in
   which the ``clientSource`` field is ``["203.0.113.0"]`` the server is
   unable to authenticate the user.

For more information on authentication in MongoDB, see
`authentication`.

## Behavior

### Replica set

.. |command| replace:: `db.updateRole()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

### Scope

Except for roles created in the ``admin`` database, a role can only
include privileges that apply to its database and can only inherit from
other roles in its database.

A role created in the ``admin`` database can include privileges that
apply to the ``admin`` database, other databases or to the
`cluster` resource, and can inherit from roles
in other databases as well as the ``admin`` database.

### Privileges

When you specify the ``privileges`` array, you can specify `privileges` to apply to
multiple collections in a database or to an entire database.

The following syntax specifies privileges on multiple collections in the
``products`` database. 

```javascript
privileges: [
     {
     resource: { db: 'products', collection: 'coll1' },
     actions: [ 'bypassDocumentValidation' ]
     },
     {
     resource: { db: 'products', collection: 'coll2' },
     actions: [ 'bypassDocumentValidation' ]
     }     
]
```

The following syntax specifies privileges on all collections in the
``products`` database. 

```javascript
privileges: [
     {
     resource: { db: 'products', collection: '' },
     actions: [ 'bypassDocumentValidation' ]
     }
]
```

## Required Access

You must have the :authaction:`revokeRole` :ref:`action
<security-user-actions>` on all databases in order to update a role.

You must have the :authaction:`grantRole` :ref:`action
<security-user-actions>` on the database of each role in the ``roles`` array
to update the array.

You must have the :authaction:`grantRole`
`action` on the database of each privilege
in the ``privileges`` array to update the array. If a privilege's
resource spans databases, you must have :authaction:`grantRole` on the
``admin`` database. A privilege spans databases if the privilege is any of
the following:

- a collection in all databases

- all collections and all database

- the ``cluster`` resource

You must have the :authaction:`setAuthenticationRestriction`
`action` on the database of the target
role to update a role's ``authenticationRestrictions`` document.

## Example

The following `db.updateRole()` method replaces the
:data:`~admin.system.roles.privileges` and the
:data:`~admin.system.roles.roles` for the ``inventoryControl`` role
that exists in the ``products`` database. The method runs on the
database that contains ``inventoryControl``:

```javascript
use products
db.updateRole(
    "inventoryControl",
    {
      privileges:
          [
            {
              resource: { db:"products", collection:"clothing" },
              actions: [ "update", "createCollection", "createIndex"]
            }
          ],
      roles:
          [
            {
              role: "read",
              db: "products"
            }
          ]
    },
    { w:"majority" }
)
```

To view a role's privileges, use the `rolesInfo` command.
