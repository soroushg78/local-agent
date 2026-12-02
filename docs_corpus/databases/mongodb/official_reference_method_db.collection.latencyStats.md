=============================================

# db.collection.latencyStats() (mongosh method)

## Definition

.. method:: db.collection.latencyStats(options)

   .. |dbcommand| replace:: ``latencyStats`` field returned by the
      `collStats` command
   
   `db.collection.latencyStats()` returns latency
   statistics for a given collection. It is a wrapper around
   `$collStats`.

   This method has the form:

   .. code-block:: javascript

      db.collection.latencyStats( { histograms: <boolean> } )

   The ``histograms`` argument is an optional boolean. If
   ``histograms: true`` then `~db.collection.latencyStats()` adds
   latency histograms to the return document.

.. seealso::

   `$collStats`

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

## Output

`~db.collection.latencyStats()` returns a document containing
a field ``latencyStats``, containing the following fields:

Each of these fields contains an embedded document with the
following fields:

.. [#inclusive_symbols] 

    - The ``(`` symbol notation on this page means the value is exclusive.
    - The ``]`` symbol notation on this page means the value is inclusive.

## Examples

You can run `~db.collection.latencyStats()` in
`~bin.mongosh` as follows:

```javascript
db.data.latencyStats( { histograms: true } ).pretty()
```

`~db.collection.latencyStats()` returns a document such as
the following:

```javascript
{
  "ns" : "test.data",
  "localTime" : ISODate("2016-11-01T21:56:28.962Z"),
  "latencyStats" : {
    "reads" : {
      "histogram" : [
        {
          "micros" : Long(16),
          "count" : Long(6)
        },
        {
          "micros" : Long(512),
          "count" : Long(1)
        }
      ],
      "latency" : Long(747),
      "ops" : Long(7)
    },
    "writes" : {
      "histogram" : [
        {
          "micros" : Long(64),
          "count" : Long(1)
        },
        {
          "micros" : Long(24576),
          "count" : Long(1)
        }
      ],
      "latency" : Long(26845),
      "ops" : Long(2)
    },
    "commands" : {
      "histogram" : [ ],
      "latency" : Long(0),
      "ops" : Long(0)
    }
  }
}
```
