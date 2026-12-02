.. _server-binData-method:

# BinData() (mongosh method)

## Definition

Creates a binary data object.

``BinData`` has the following syntax:

.. method:: BinData(<sub_type>,<buffer>)

   .. list-table::
      :header-rows: 1
      :widths: 20 20 60

      * - Parameter

        - Type

        - Description

      * - ``sub_type``

        - integer

        - The `binary subtype`

      * - ``buffer``

        - string

        - The buffer object containing binary data. Must be a base 64
          encoded string value.

   :returns: A binary data object.

.. _binData-subtype:

### Binary Subtypes

Specify one of the following values for ``sub_type``:

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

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

## Examples

### Insert a ``BinData()`` Object

Use the ``BinData()`` constructor to create the ``bdata`` variable.

```javascript
var bdata = BinData(0, "gf1UcxdHTJ2HQ/EGQrO7mQ==")
```

Insert the object into the ``testbin`` collection.

```javascript
db.testbin.insertOne( { _id : 1, bin_data: bdata } )
```

Query the ``testbin`` collection for the inserted document.

```javascript
db.testbin.find()
```

You can see the binary ``buffer`` stored in the collection.

```javascript
{
  _id: 1,
  bin_data: Binary(Buffer.from("81fd547317474c9d8743f10642b3bb99", "hex"), 0) 
}
```

### Get the Length of ``BinData()`` Object

Use the ``BinData()`` constructor to create the ``bdata`` variable.

```javascript
var bdata = BinData(0, "gf1UcxdHTJ2HQ/EGQrO7mQ==")
```

Use ``.length()`` to return the bit length of the object.

```javascript
bdata.length()
```

The returned value is:

```javascript
16
```
