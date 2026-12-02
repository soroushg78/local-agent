.. _cursor-maxTimeMS:

# cursor.maxTimeMS() (mongosh method)

## Definition

.. method:: cursor.maxTimeMS(<time limit>)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Specifies a cumulative time limit in milliseconds for processing
   operations on a cursor.

   The `~cursor.maxTimeMS()` method has the following prototype
   form:

   .. code-block:: javascript

      db.collection.find(
         { <query> },
         { <projection> }
      ).maxTimeMS( <milliseconds> )

   The `~cursor.maxTimeMS()` method has the following
   parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description

      * - ``milliseconds``
        - integer
        - Specifies a cumulative time limit in milliseconds for processing operations
          on the cursor.

> **Note:** 

   `~cursor.maxTimeMS()` is not related to the
   ``NoCursorTimeout`` query flag. `~cursor.maxTimeMS()`
   relates to processing time, while ``NoCursorTimeout`` relates
   to idle time. A cursor's idle time does not contribute towards its
   processing time.

   The `~cursor.maxAwaitTimeMS()` method sets a limit on how
   long a `tailable cursor` waits
   for the next response. It does not set a limit on total processing
   time.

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

.. _cursor-maxtimems-behaviors:

## Behaviors

MongoDB targets operations for termination if the associated cursor
exceeds its allotted time limit. MongoDB terminates operations that
exceed their allotted time limit using the same mechanism as
`db.killOp()`. MongoDB only terminates an operation at one of
its designated :term:`interrupt points <interrupt point>`.

MongoDB does not count network latency between the client and the
server towards a cursor's time limit. For a sharded cluster, however,
MongoDB does include the latency between the `~bin.mongos` and
`~bin.mongod` instances towards this time limit.

Queries that generate multiple batches of results continue to return
batches until the cursor exceeds its allotted time limit.

### Session Idle Timeout Overrides ``maxTimeMS``

For example, consider a `~db.collection.find()` operation with
the `~cursor.maxTimeMS` configured for a timeout of 31 minutes.
The server returns a cursor along with a batch of documents defined by
the `cursor.batchSize()` of the `~db.collection.find()`.
The session refreshes each time the application requests a new batch of
documents from the server. However, if the application takes longer than
30 minutes to process the current batch of documents, the session is
marked as expired and closed. When the server closes the session, it
also kills the cursor *despite* the cursor being configured with
`~cursor.maxTimeMS` greater than 30 minutes. When the
application requests the next batch of documents, the server returns an
error.

For operations that return a cursor, if the cursor may be idle for
longer than 30 minutes, issue the operation within an explicit session
using `Mongo.startSession()` and periodically refresh the
session using the `refreshSessions` command. For example:

```javascript
var session = db.getMongo().startSession()
var sessionId = session
sessionId  // show the sessionId

var cursor = session.getDatabase("examples").getCollection("data").find().noCursorTimeout()
var refreshTimestamp = new Date() // take note of time at operation start

while (cursor.hasNext()) {
  
  // Check if more than 5 minutes have passed since the last refresh
  if ( (new Date()-refreshTimestamp)/1000 > 300 ) { 
    print("refreshing session")
    db.adminCommand({"refreshSessions" : [sessionId]})
    refreshTimestamp = new Date()
  }

  // process cursor normally
  
}
```

In the example operation, the `db.collection.find()` method is
associated with an explicit session. The cursor is configured with
`cursor.maxTimeMS()` to keep the cursor open for at least 31
minutes. The ``while`` loop includes a block that uses
`refreshSessions` to refresh the session every 5 minutes.
Since the session will never exceed the 30 minute idle timeout, the
cursor can remain open up to the configured
`~cursor.maxTimeMS()`.

For MongoDB drivers, defer to the :driver:`driver documentation
</>` for instructions and syntax for creating sessions. 

.. seealso::

   :limit:`Session Idle Timeout`

### Default Timeout for All Operations

Starting in MongoDB 8.0, you can use the :parameter:`defaultMaxTimeMS`
cluster parameter to specify a default time limit for individual read
operations to complete. If a query specifies a
`~cursor.maxTimeMS()` option, that value overrides the
``defaultMaxTimeMS`` value.

## Examples

.. example:: The following query specifies a time limit of 50 milliseconds:

   .. code-block:: javascript

      db.collection.find({description: /August [0-9]+, 1969/}).maxTimeMS(50)
