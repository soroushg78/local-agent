==============================

# db.dropUser() (mongosh method)

## Definition

.. method:: db.dropUser(username, writeConcern)

   Removes the user from the current database.

   .. |dbcommand| replace:: `dropUser` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   The `db.dropUser()` method takes the following arguments:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``username``
        - string
        - The name of the user to remove from the database.
      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

   The `db.dropUser()` method wraps the `dropUser`
   command.

   .. include:: /includes/check-before-dropping-useradmin.rst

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

.. |command| replace:: `db.dropUser()`

If run on a replica set, |command| is executed using
:writeconcern:`"majority"` write concern by default.

## Required Access

.. |local-cmd-name| replace:: `db.dropUser()`

You must have the :authaction:`dropUser` :ref:`action
<security-user-actions>` on a database to drop a user from that database.

## Example

The following `db.dropUser()` operation drops the ``reportUser1``
user on the ``products`` database.

```javascript
use products
db.dropUser("reportUser1", {w: "majority", wtimeout: 5000})
```
