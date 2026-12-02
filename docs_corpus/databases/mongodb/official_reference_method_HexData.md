.. _server-HexData-method:

# HexData() (mongosh method)

## Definition

Creates a binary data object from hexadecimal data.

## Syntax

``HexData()`` has the following syntax:

.. method:: HexData( <subType>, <buffer> )

   :returns: Binary data object.

## Command Fields

The command takes these fields:

> **Note:** 

   ``mongosh`` silently stops parsing at the first non-hex character, unlike the 
   legacy shell which rejects invalid hex characters. To determine if your 
   ``HexData()`` output is valid, you can use the ``.toString('hex')`` method on the 
   ``HexData()`` output and compare that string against the original input string
   using a case-insensitive comparison.

## Examples

.. procedure::
   :style: normal

   .. step:: Create the example collection

      Use ``HexData()`` to insert a document with binary data created
      from a hexadecimal string into a test collection:

      .. code-block:: javascript

         db.hexCollection.insertOne( {
            _id: 0, hexField: HexData( 0, "123456abcdef" )
         } )

   .. step:: Retrieve the document

      To return the document, run the following ``find`` command:

      .. code-block:: javascript

         db.hexCollection.find()

      Output shows the ``hexField`` value as a base 64 number using
      `Binary.createFromBase64`:

      .. code-block:: javascript
         :copyable: false

         [ { _id: 0, hexField: Binary.createFromBase64('EjRWq83v', 0) } ]

## Learn More

- `BinData()`
- `Binary.createFromBase64()`
