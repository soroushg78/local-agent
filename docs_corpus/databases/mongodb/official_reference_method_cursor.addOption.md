===================================

# cursor.addOption() (mongosh method)

## Definition

.. method:: cursor.addOption(flag)

   .. include:: /includes/fact-mongosh-shell-method.rst

   .. note:: Deprecated since v3.2

      Starting in v3.2, the ``cursor.addOption()`` operator is
      deprecated in `~bin.mongo`. Use available :ref:`cursor
      methods <doc-cursor-methods>` instead.

   Used to change query behavior by setting the flags listed below.

   The ``cursor.addOption()`` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
        - Type
        - Description
      * - ``flag``
        - flag
        - For `~bin.mongosh`, you can use the cursor flags
          listed below. For the driver-specific list, see your
          :driver:`driver documentation </>`.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command has limited support in all {+atlas+} clusters.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. _cursor-flags:

## Flags

`~bin.mongosh` provides several additional cursor flags to
modify the behavior of the cursor.

## Example

The following example adds the ``DBQuery.Option.tailable`` flag and the
``DBQuery.Option.awaitData`` flag to ensure that the query returns a
`tailable cursor`. The sequence
creates a cursor. After returning the full result set, it waits for the
default interval of 1000 milliseconds so that it can capture
and return additional data added during the query:

```javascript
var t = db.myCappedCollection;
var cursor = t.find().addOption(DBQuery.Option.tailable).
                      addOption(DBQuery.Option.awaitData)
```

> **Note:** 

   Adding incorrect wire protocol flags can cause problems and/or
   extra server load.
