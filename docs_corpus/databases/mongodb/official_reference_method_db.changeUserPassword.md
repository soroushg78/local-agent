========================================

# db.changeUserPassword() (mongosh method)

## Definition

.. method:: db.changeUserPassword(username, password)

   Updates a user's password. Run the method in the database where the
   user is defined, i.e. the database you :method:`created
   <db.createUser()>` the user.

   .. |dbcommand| replace:: `updateUser` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``username``
        - string
        - The name of the user whose password you wish to change.
      * - ``password``
        - string
        - The user's password. The value can be either:

          - the user's password in cleartext string, or
          - `passwordPrompt()` to prompt for the user's password. 

            .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

      * - ``writeConcern``
        - document
        - .. include:: /includes/fact-write-concern-spec-link.rst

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

## Required Access

To modify the password of another user on a database, you must have the
:authaction:`changePassword` `action`
on that database.

## Behavior

.. |command| replace:: `db.changeUserPassword()`

> **Note:** 

   By default, |command| sends all specified data to the MongoDB 
   instance in cleartext, even if using `passwordPrompt()`. Use
   TLS transport encryption to protect communications between clients
   and the server, including the password sent by |command|. For
   instructions on enabling TLS transport encryption, see
   `/tutorial/configure-ssl`.

   MongoDB does not store the password in cleartext. The password
   is only vulnerable in transit between the client and the 
   server, and only if TLS transport encryption is not enabled.

## Example

The following operation changes the password of the user named
``accountUser`` in the ``products`` database to ``SOh3TbYhx8ypJPxmt1oOfL``:

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

```javascript
use products
db.changeUserPassword("accountUser", passwordPrompt())
```

When prompted in `~bin.mongosh` for the password, enter
the new password.

You can also pass the new password directly to
`db.changeUserPassword()`:

```javascript
use products
db.changeUserPassword("accountUser", "SOh3TbYhx8ypJPxmt1oOfL")
```
