.. _db-auth-method:

# db.auth() (mongosh method)

## Definition

.. method:: db.auth()

   Allows a user to authenticate to the database from within the
   shell.

   .. tip::

      .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

      .. include:: /includes/extracts/4.4-changes-passwordPrompt.rst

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

## Syntax

The `db.auth()` has the following syntax forms:

.. _db-auth-syntax-username-password:

### ``db.auth(<username>, <password>)``

You can either:

- Omit the password to prompt the user to enter a password:

  .. code-block:: javascript

      db.auth( <username> )

- Use `passwordPrompt()` to prompt the user to enter
  a password:
  
  .. code-block:: javascript

      db.auth( <username>, passwordPrompt() )

- Specify a cleartext password.

  .. code-block:: javascript

      db.auth( <username>, <password> )

.. _db-auth-syntax-user-document:

### ``db.auth(<user document>)``

```javascript
db.auth( {
   user: <username>,
   pwd: passwordPrompt(),   // Or "<cleartext password>"
   mechanism: <authentication mechanism>,
   digestPassword: <boolean>
} )
```

       

   * - ``pwd``

     - string

     - The user's password. The value can be either:
       
       - the user's password in cleartext string, or
       
       - `passwordPrompt()` to prompt for the user's password. 
              
         .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

          When using the user document syntax, you cannot omit the
          ``pwd``.
       
       

   * - ``mechanism``

     - string

     - Optional. The :option:`authentication mechanism <mongosh --authenticationMechanism>` 
       to use.

       For available mechanisms, see :option:`authentication mechanisms <mongosh --authenticationMechanism>`.

       If unspecified, uses the `hello` command to determine
       the SASL mechanism or mechanisms for the specified user. See
       :data:`~hello.saslSupportedMechs`.

   * - ``digestPassword``

     - boolean

     - Optional. Determines whether or not the supplied password should be pre-hashed
       before being used with the specified authentication mechanism. 
       
       - For `SCRAM-SHA-1`, although you may
         specify ``true``, setting this value to ``true`` does not improve
         security and may interfere with credentials using other mechanisms.
       
       - For all other methods, this value must be set to ``false``
         (default value). Any other value will result in authentication
         failure since those methods do not understand MongoDB pre-hashing.
       
       The default value is ``false``.

.. |operation-name| replace:: `db.auth()`

> **Note:** 

   `~bin.mongosh` excludes all |operation-name| operations
   from the saved history.

Returns
  `db.auth()` returns ``0`` when authentication is
  **not** successful, and ``1`` when the operation is successful.

## Behavior

.. |operation| replace:: `db.auth()`

### Client Disconnection

## Example

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

   .. include:: /includes/extracts/4.4-changes-passwordPrompt.rst

### Authenticate after Connecting to the Shell

To authenticate after connecting `~bin.mongosh`, issue
`db.auth()` in the user's :ref:`authentication database
<authentication-database>`:

```javascript
use test
db.auth( "myTestDBUser", passwordPrompt() )
```

You can omit the ``password`` value entirely to prompt the user to enter their 
password:

```javascript
use test
db.auth( "myTestDBUser" )
```

Starting in MongoDB 5.0, if your connection specifies the 
``--apiStrict`` option, you may not use the `db.auth()` 
method to:

- Authenticate again as the same user on the same database.
- Authenticate as a different user when previously authenticated 
  on the same database.
- Authenticate with a new database when previously authenticated on a 
  different database.

### Authenticate when Connecting to the Shell

Alternatively, you can use `~bin.mongosh`'s
command-line options :option:`--username <mongosh --username>`,
:option:`--password <mongosh --password>`,
:option:`--authenticationDatabase <mongosh --authenticationDatabase>`,
and :option:`--authenticationMechanism <mongosh
--authenticationMechanism>` to specify authentication credentials when
connecting `~bin.mongosh`:

```bash
mongosh --username "myTestDBUser" --password --authenticationDatabase test --authenticationMechanism SCRAM-SHA-256
```
