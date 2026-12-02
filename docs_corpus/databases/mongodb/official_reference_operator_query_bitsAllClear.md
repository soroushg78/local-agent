========================================

# $bitsAllClear (query predicate operator)

.. query:: $bitsAllClear

   `$bitsAllClear` matches documents where *all* of the bit positions
   given by the query are clear (i.e. ``0``) in ``field``.

   .. include:: /includes/extracts/fact-query-bitsallclear-description.rst

## Behavior

The :term:`endianness` of your system depends on the architecture of 
your machine. Numbers in BSON data are always stored as 
:term:`little-endian`, if your system is :term:`big-endian` this means 
that numeric data is converted between big and little endian.

In the context of the bit-test match expression operators:

- `$bitsAnySet`
- `$bitsAnyClear`
- `$bitsAllSet` 
- `$bitsAllClear` 

:bsontype:`BinData <Binary>` values act as 
`bitmasks <https://en.wikipedia.org/wiki/Mask_(computing)>`__ and are 
interpreted as though they are arbitrary-length unsigned little-endian 
numbers. The lowest-addressable byte is always interpreted as the least
significant byte. Similarly, the highest-addressable byte in the ``BinData``
is always interpreted as the most significant byte.

### Indexes

### Floating Point Values

### Sign Extension

## Examples

### Bit Position Array

The following query uses the `$bitsAllClear` operator to test
whether field ``a`` has bits clear at position ``1`` and position
``5``, where the least significant bit is position ``0``.

```javascript
db.collection.find( { a: { $bitsAllClear: [ 1, 5 ] } } )
```

The query matches the following documents:

```javascript
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20, "binaryValueofA" : "00010100" }
```

### Integer Bitmask

The following query uses the `$bitsAllClear` operator to test
whether field ``a`` has bits clear at positions ``0``, ``1``, and ``5``
(the binary representation of the bitmask ``35`` is ``00100011``).

```javascript
db.collection.find( { a: { $bitsAllClear: 35 } } )
```

The query matches the following documents:

```javascript
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20, "binaryValueofA" : "00010100" }
```

### BinData Bitmask

The following query uses the `$bitsAllClear` operator:

```javascript
db.collection.find( { a: { $bitsAllClear: BinData(0, "IA==") } } )
```

The query:

- Specifies ``0`` as the first value for :bsontype:`BinData
  <data_binary>`, which indicates ``IA==`` should be interpreted as
  binary. The base-64 value ``IA==`` in binary is ``00100000``, which
  has ``1`` in position 5.

- Uses `$bitsAllClear` to return documents where the ``a`` field
  has a clear bit ``0`` in position 5 of the binary value.

The query returns the following documents:

```javascript
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20, "binaryValueofA" : "00010100" }
```
