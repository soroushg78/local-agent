================================

# db.createRole() (mongosh method)

## Definition

.. method:: db.createRole(role, writeConcern)

   Creates a role in a database. You can specify privileges for the
   role by explicitly listing the privileges or by having the role
   inherit privileges from other roles or both. The role applies to
   the database on which you run the method.

   .. |dbcommand| replace:: `createRole` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.createRole()` method accepts the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``role``
        - document
        - A document containing the name of the role and the role definition.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   The ``role`` document has the following form:

   .. code-block:: javascript

      {
        role: "<name>",
        privileges: [
           { resource: { <resource> }, actions: [ "<action>", ... ] },
           ...
        ],
        roles: [
           { role: "<role>", db: "<database>" } | "<role>",
            ...
        ],
        authenticationRestrictions: [
          {
            clientSource: ["<IP>" | "<CIDR range>", ...],
            serverAddress: ["<IP>" | "<CIDR range>", ...]
          },
          ...
        ]
      }

   The ``role`` document has the following fields:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Field
   
        - Type
   
        - Description
   
      * - ``role``
   
        - string
   
        - The name of the new role.
          
          
   
      * - ``privileges``
   
        - array
   
        - The privileges to grant the role. A privilege consists of a resource
          and permitted actions. For the syntax of a privilege, see the
          :data:`~admin.system.roles.privileges` array.
          
          You must include the ``privileges`` field. Use an
          empty array to specify *no* privileges.
          
          
   
      * - ``roles``
   
        - array
   
        - An array of roles from which this role inherits privileges.
          
          You must include the ``roles`` field. Use an empty array to specify
          *no* roles to inherit from.
          
          
   
      * - ``authenticationRestrictions``
   
        - array
   
        - Optional.
          
          .. include:: /includes/fact-auth-restrictions-role-desc.rst
          

### Roles

.. |local-cmd-name| replace:: `db.createRole()`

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

.. |command| replace:: `db.createRole()`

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

The `db.createRole()` method returns a *duplicate role* error
if the role already exists in the database.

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

To create a role in a database, you must have:

- the :authaction:`createRole` `action` on
  that `database resource`.

- the :authaction:`grantRole` `action` on
  that database to specify privileges for the new role as well as to
  specify roles to inherit from.

Built-in roles :authrole:`userAdmin` and
:authrole:`userAdminAnyDatabase` provide :authaction:`createRole` and
:authaction:`grantRole` actions on their respective :doc:`resources
</reference/resource-document>`.

To create a role with ``authenticationRestrictions`` specified, you
must have the :authaction:`setAuthenticationRestriction`
`action` on the
`database resource` which the role is
created.

## Example

The following `db.createRole()` method creates the
``myClusterwideAdmin`` role on the ``admin`` database:

```javascript
use admin
db.createRole(
   {
     role: "myClusterwideAdmin",
     privileges: [
       { resource: { cluster: true }, actions: [ "addShard" ] },
       { resource: { db: "config", collection: "" }, actions: [ "find", "update", "insert", "remove" ] },
       { resource: { db: "users", collection: "usersCollection" }, actions: [ "update", "insert", "remove" ] },
       { resource: { db: "", collection: "" }, actions: [ "find" ] }
     ],
     roles: [
       { role: "read", db: "admin" }
     ]
   },
   { w: "majority" , wtimeout: 5000 }
)
```
