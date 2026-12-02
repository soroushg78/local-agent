=================================

# cursor.comment() (mongosh method)

## Definition

.. method:: cursor.comment()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Adds a ``comment`` field to the query.

   `cursor.comment()` has the following syntax:

   .. code-block:: javascript

      cursor.comment( <string> )

   `~cursor.comment()` has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``comment``
   
        - string
   
        - The comment to apply to the query.
          
          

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

`~cursor.comment()` associates a comment string with the
find operation. This can make it easier to track a particular query in the
following diagnostic outputs:

- The :data:`system.profile <<database>.system.profile>`
- The :data:`QUERY` `log` component
- `db.currentOp()`

See `configure log verbosity` for the
`~bin.mongod` log, the
`Database Profiler tutorial`, or
the `db.currentOp()` command.

## Example

The following operation attaches a comment to a query on the ``restaurants``
collection:

```javascript
db.restaurants.find(
   { "borough" : "Manhattan" }
).comment( "Find all Manhattan restaurants" )
```

## Output Examples

### :data:`system.profile <<database>.system.profile>`

The following is an excerpt from the
:data:`system.profile <<database>.system.profile>`:

```javascript
{
   "op" : "query",
   "ns" : "guidebook.restaurant",
   "query" : {
      "find" : "restaurant",
      "filter" : {
         "borough" : "Manhattan"
      },
      "comment" : "Find all Manhattan restaurants"
   },
   ...
}
```

### :binary:`~bin.mongod` :ref:`log <log-messages-ref>`

The following is an excerpt from the `~bin.mongod` log. It has been
formatted for readability.

> **Note:** 

   The verbosity level for :data:`QUERY` must be greater than ``0``.
   See `log-messages-configure-verbosity`

```javascript
2015-11-23T13:09:16.202-05:00 I COMMAND  [conn1]
   command guidebook.restaurant command: find {
      find: "restaurant",
      filter: { "borough" : "Manhattan" },
      comment: "Find all Manhattan restaurants"
   }
   ...
```

### :method:`db.currentOp()`

Suppose the following operation is currently running on a `~bin.mongod`
instance:

```javascript
db.restaurants.find(
   { "borough" : "Manhattan" }
).comment("Find all Manhattan restaurants")
```

Running the `db.currentOp()` command returns the following:

```javascript
{
   "inprog" : [
      {
         "host" : "198.51.100.1:27017",
         "desc" : "conn3",
         "connectionId" : 3,
         ...

         "op" : "query",
         "ns" : "test.$cmd",
         "command" : {
            "find" : "restaurants",
            "filter" : {
               "borough" : "Manhattan"
            },
            "comment" : "Find all Manhattan restaurants",
            "$db" : "test"
         },
         "numYields" : 0,
         ...
      }
   ],
   "ok" : 1
}
```
