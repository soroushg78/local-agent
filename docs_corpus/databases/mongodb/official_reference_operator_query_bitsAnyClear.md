========================================

# $bitsAnyClear (query predicate operator)

.. query:: $bitsAnyClear

   `$bitsAnyClear` matches documents where *any* of the bit positions
   given by the query are clear (i.e. ``0``) in ``field``.

   .. include:: /includes/extracts/fact-query-bitsanyclear-description.rst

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

The following query uses the `$bitsAnyClear` operator to test
whether field ``a`` has either bit position ``1`` or bit position ``5`` clear,
where the least significant bit is position ``0``.

```javascript
db.collection.find( { a: { $bitsAnyClear: [ 1, 5 ] } } )
```

The query matches the following documents:

```javascript
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20.0, "binaryValueofA" : "00010100" }
```

### Integer Bitmask

The following query uses the `$bitsAnyClear` operator to test
whether field ``a`` has any bits clear at positions ``0``, ``1``, and ``5``
(the binary representation of the bitmask ``35`` is ``00100011``).

```javascript
db.collection.find( { a: { $bitsAnyClear: 35 } } )
```

The query matches the following documents:

```javascript
{ "_id" : 1, "a" : 54, "binaryValueofA" : "00110110" }
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20.0, "binaryValueofA" : "00010100" }
{ "_id" : 4, "a" : BinData(0,"Zg=="), "binaryValueofA" : "01100110" }
```

### BinData Bitmask

The following query uses the `$bitsAnyClear` operator to test
whether field ``a`` has any bits clear at positions ``4`` and ``5``
(the binary representation of ``BinData(0, "MA==")`` is ``00110000``).

```javascript
db.collection.find( { a: { $bitsAnyClear: BinData(0, "MA==") } } )
```

The query matches the following documents:

```javascript
{ "_id" : 2, "a" : 20, "binaryValueofA" : "00010100" }
{ "_id" : 3, "a" : 20.0, "binaryValueofA" : "00010100" }
{ "_id" : 4, "a" : BinData(0,"Zg=="), "binaryValueofA" : "01100110" }
```
