.. _cursor-noCursorTimeout:

# cursor.noCursorTimeout() (mongosh method)

## Definition

.. method:: cursor.noCursorTimeout()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Instructs the server to avoid closing a cursor automatically after a period
   of inactivity.

   The `~cursor.noCursorTimeout()` method has the following
   prototype form:

   .. code-block:: javascript

      db.collection.find(<query>).noCursorTimeout()

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Behavior

### Session Idle Timeout Overrides ``noCursorTimeout``

Consider an application that issues a `db.collection.find()`
with `cursor.noCursorTimeout`. The server returns a cursor along
with a batch of documents defined by the `cursor.batchSize()` of
the `~db.collection.find()`. The session refreshes each time the
application requests a new batch of documents from the server. However,
if the application takes longer than 30 minutes to process the current
batch of documents, the session is marked as expired and closed. When
the server closes the session, it also kills the cursor *despite* the
cursor being configured with `~cursor.noCursorTimeout`. When the
application requests the next batch of documents, the server returns an
error.

.. _refresh-session-cursor-example:

### Refresh a Cursor with ``refreshSessions``

For operations that return a cursor, if the cursor may be idle for
longer than 30 minutes, issue the operation within an explicit session
using `Mongo.startSession()` and periodically refresh the
session using the `refreshSessions` command. For example:

```bash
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
`cursor.noCursorTimeout()` to prevent the server from closing
the cursor if idle. The ``while`` loop includes a block that uses
`refreshSessions` to refresh the session every 5 minutes.
Since the session will never exceed the 30 minute idle timeout, the
cursor can remain open indefinitely.

For MongoDB drivers, defer to the :driver:`driver documentation
</>` for instructions and syntax for creating sessions.
