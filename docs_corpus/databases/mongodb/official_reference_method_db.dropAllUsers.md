==================================

# db.dropAllUsers() (mongosh method)

## Definition

.. method:: db.dropAllUsers(writeConcern)

   Removes all users from the current database.

   .. |dbcommand| replace:: `dropAllUsersFromDatabase` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   .. warning::

      The `db.dropAllUsers` method removes all users from the
      database.

   The `db.dropAllUsers` method takes the following arguments:

   .. |local-cmd-name| replace:: `db.dropAllUsers()`

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Field
        - Type
        - Description
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   The `db.dropAllUsers()` method wraps the
   `dropAllUsersFromDatabase` command.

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

.. |command| replace:: `db.dropAllUsers()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

You must have the :authaction:`dropUser` :ref:`action
<security-user-actions>` on a database to drop a user from that database.

## Example

The following `db.dropAllUsers()` operation drops every user from
the ``products`` database.

```javascript
use products
db.dropAllUsers( {w: "majority", wtimeout: 5000} )
```

The ``n`` field in the results document shows the number of users
removed:

```javascript
{ "n" : 12, "ok" : 1 }
```
