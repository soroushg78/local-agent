==================================

# db.adminCommand() (mongosh method)

> **Note:** ``mongosh`` Method

   This page documents a `~bin.mongosh` method. This is *not*
   the documentation for a language-specific driver, such as Node.js.

   For MongoDB API drivers, refer to the language-specific
   :driver:`MongoDB driver documentation </>`.

## Definition

.. method:: db.adminCommand(command)

   Provides a helper to run specified :doc:`database commands
   </reference/command>` against the ``admin`` database.

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``command``
   
        - document or string
   
        - A :term:`database command`, specified either in :term:`document` form
          or as a string. If specified as a string, the command cannot include
          any arguments.
          

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Behavior

`db.adminCommand` runs commands against the ``admin``
database regardless of the database context in which it runs.
The following commands are equivalent:

```javascript
db.getSiblingDB("admin").runCommand(<command>)

db.adminCommand(<command>)
```

For a list of available administrative database commands, see
`database-commands`.

> **Note:** 

   For a `~bin.mongod` or `~bin.mongos` running with
   :setting:`~security.authorization`, the authorized user must have
   the appropriate privileges to run the database command. See the
   reference documentation for the command for more information on
   security requirements.

.. _db-adminCommand-response:

## Response

The method returns a response document that contains the following
fields:

.. _admincommand-examples:

## Examples

### killOp

The following example uses the `db.adminCommand()`
method to execute a `killOp` command to terminate an
operation with ``opid 724``. `killOp` is an administrative
command and must be run against the ``admin`` database.

```javascript
db.adminCommand( { "killOp": 1, "op": 724 } )
```

### renameCollection

The following example uses `db.adminCommand()` to execute
the `renameCollection` administrative database command
to rename the ``orders`` collection in the ``test`` database to
``orders-2016``.

```javascript
db.adminCommand(
  {
     renameCollection: "test.orders",
     to: "test.orders-2016"
  }
)
```

### createUser

The following example uses the `db.adminCommand()` method to
create a user named ``bruce`` with the :authrole:`dbOwner` role on the
``admin`` database.

> **Note:** 

   .. include:: /includes/extracts/4.2-changes-passwordPrompt.rst

```javascript
db.adminCommand(
  {
    createUser: "bruce",
    pwd: passwordPrompt(),  // or <cleartext password>
    roles: [
      { role: "dbOwner", db: "admin" }
    ]
  }
)
```
