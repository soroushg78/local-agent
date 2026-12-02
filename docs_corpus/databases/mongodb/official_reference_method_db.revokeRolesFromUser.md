=========================================

# db.revokeRolesFromUser() (mongosh method)

## Definition

.. method:: db.revokeRolesFromUser()

   Removes one or more roles from a user on the current
   database. 
   
   .. |dbcommand| replace:: `revokeRolesFromUser` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.revokeRolesFromUser()` method uses the
   following syntax:

   .. code-block:: javascript

      db.revokeRolesFromUser( "<username>", [ <roles> ], { <writeConcern> } )

   The `db.revokeRolesFromUser()` method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``user``
        - string
        - The name of the user from whom to revoke roles.
      * - ``roles``
        - array
        - The roles to remove from the user.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   .. |local-cmd-name| replace:: `db.revokeRolesFromUser()`
   .. include:: /includes/fact-roles-array-contents.rst

   The `db.revokeRolesFromUser()` method wraps the
   `revokeRolesFromUser` command.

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

.. |command| replace:: `db.revokeRolesFromUser()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`revokeRole` :ref:`action
<security-user-actions>` on a database to revoke a role on that database.

## Example

The ``accountUser01`` user in the ``products`` database has the following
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

The following `db.revokeRolesFromUser()` method removes the two of
the user's roles: the :authrole:`read` role on the ``stock`` database and
the :authrole:`readWrite` role on the ``products`` database, which is also
the database on which the method runs:

```javascript
use products
db.revokeRolesFromUser( "accountUser01",
                        [ { role: "read", db: "stock" }, "readWrite" ],
                        { w: "majority" }
                      )
```

The user ``accountUser01`` user in the ``products`` database now has only
one remaining role:

```javascript
"roles" : [
    { "role" : "assetsReader",
      "db" : "assets"
    }
]
```
