===========================

# db.stats() (mongosh method)

## Description

.. method:: db.stats(scale)

   Returns statistics that reflect the use state of a single :term:`database`.

   The `db.stats()` method is a wrapper around the
   `dbStats` database command. 

## Compatibility

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command has limited support in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Parameters

The `db.stats()` method has the following optional parameters:

## Output

The `db.stats()` method returns a :term:`document` with
statistics about the database system's state. A complete listing,
including `freeStorage` details, resembles
the following:

```javascript
{
  db: 'test',
  collections: 2,
  views: 0,
  objects: 1689,
  avgObjSize: 52.56542332741267,
  dataSize: 86.7021484375,
  storageSize: 100,
  freeStorageSize: 32,
  indexes: 2,
  indexSize: 116,
  indexFreeStorageSize: 36,
  totalSize: 216,
  totalFreeStorageSize: 68,
  scaleFactor: 1024,
  fsUsedSize: 60155820,
  fsTotalSize: 61255492,
  ok: 1,
  '$clusterTime': {
    clusterTime: Timestamp({ t: 1646085664, i: 1 }),
    signature: {
      hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
      keyId: Long("0")
    }
  },
  operationTime: Timestamp({ t: 1646085664, i: 1 })
}
```

For an explanation of the output, see `dbstats-output`.

## Behavior

### Accuracy after Unexpected Shutdown

.. |cmd| replace:: `db.stats`
.. |opt| replace:: count and size

After an unclean shutdown of a `~bin.mongod` using the :doc:`Wired Tiger
</core/wiredtiger>` storage engine, |opt| statistics reported by
|cmd| may be inaccurate.

The amount of drift depends on the number of insert, update, or delete
operations performed between the last :ref:`checkpoint
<storage-wiredtiger-checkpoints>` and the unclean shutdown. Checkpoints
usually occur every 60 seconds. However, `~bin.mongod` instances running
with non-default :option:`--syncdelay <mongod --syncdelay>` settings may have more or less frequent
checkpoints.

Run `validate` on each collection on the `~bin.mongod`
to restore statistics after an unclean shutdown.

After an unclean shutdown:

- `validate` updates the :ref:`count statistic
  <collstat-count>` in the `collStats` :ref:`output
  <collStats-output>` with the latest value.

- Other statistics like the number of documents inserted or removed in
  the `collStats` `output` are
  estimates.

### Replica Set Member State Restriction

.. |operations| replace:: `dbStats`

## Examples

### Scale Output Values

To return values in kilobytes, set the `scale`
to ``1024``:

```javascript
db.stats(1024)
```

> **Note:** 

   The scale factor rounds values to whole numbers.

### Return a Single Value

To return a single value, such as :data:`~dbStats.indexSize`, append
the field name to ``db.stats()``.

```javascript
db.stats().indexSize
db.stats(1024).indexSize
```

The output shows the difference between the original and scaled values.

```javascript
118784
116
```

### Return Information on Free Space Allocated to Collections

To return information on free space allocated to collections, pass the
`freeStorage` parameter to ``db.stats()``.

The following example returns the :data:`~dbStats.indexFreeStorageSize`
in kilobytes:

```javascript
db.stats( { freeStorage: 1, scale: 1024 } ).indexFreeStorageSize
```
