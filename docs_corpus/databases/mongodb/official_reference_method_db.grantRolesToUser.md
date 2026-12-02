======================================

# db.grantRolesToUser() (mongosh method)

## Definition

.. method:: db.grantRolesToUser(username, roles, writeConcern)

   Grants additional roles to a user.

   .. |dbcommand| replace:: `grantRolesToUser` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.grantRolesToUser()` method uses the following syntax:

   .. code-block:: javascript

      db.grantRolesToUser( "<username>", [ <roles> ], { <writeConcern> } )

   The `db.grantRolesToUser()` method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``user``
        - string
        - The name of the user to whom to grant roles.
      * - ``roles``
        - array
        - An array of additional roles to grant to the user.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. |local-cmd-name| replace:: `db.grantRolesToUser()`
   .. include:: /includes/fact-roles-array-contents.rst

   The `db.grantRolesToUser()` method wraps the
   `grantRolesToUser` command.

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

.. |command| replace:: `db.grantRolesToUser()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`grantRole` :ref:`action
<security-user-actions>` on a database to grant a role on that database.

## Example

Given a user ``accountUser01`` in the ``products`` database with the following
roles:

```javascript
"roles" : [
    { "role" : "assetsReader",
      "db" : "assets"
    }
]
```

The following `db.grantRolesToUser()` operation gives ``accountUser01``
the :authrole:`readWrite` role on the ``products`` database and the
:authrole:`read` role on the ``stock`` database.

```javascript
use products
db.grantRolesToUser(
   "accountUser01",
   [ "readWrite" , { role: "read", db: "stock" } ],
   { w: "majority" , wtimeout: 4000 }
)
```

The user ``accountUser01`` in the ``products`` database now has the following
roles:

```javascript
"roles" : [
    { "role" : "assetsReader",
      "db" : "assets"
    },
    { "role" : "read",
      "db" : "stock"
    },
    { "role" : "readWrite",
      "db" : "products"
    }
]
```
