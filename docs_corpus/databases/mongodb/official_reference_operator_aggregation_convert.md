==============================

# $convert (expression operator)

  :description: Learn how to use the $convert aggregation expression operator to convert values between BSON data types, including syntax, type identifiers, and examples.
  :keywords: data type, code example

## Definition

.. expression:: $convert

   Converts a value to a specified type.

## Compatibility

.. |operator-method| replace:: ``$convert``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

.. versionchanged:: 8.3

```javascript
{
   $convert:
      {
         input: <expression>,
         to: <type expression> || {
            type: <type expression>,
            subtype: <int>
         },
         base: <expression>,       // new in 8.3
         format: <string>,
         onError: <expression>,
         onNull: <expression>
      }
}
```

``$convert`` takes a document with the following fields:

In addition to `$convert`, MongoDB provides the
following aggregation operators as shorthand when the default
"onError" and "onNull" behavior is acceptable:

- `$toArray`
- `$toBool`
- `$toDate`
- `$toDecimal`
- `$toDouble`
- `$toInt`
- `$toLong`
- `$toObject`
- `$toObjectId`
- `$toString`
- `$toUUID`

.. _convert-type-identifiers:

### Type Identifiers

The ``to.type`` field accepts the following numeric and string
identifiers:

.. _convert-binary-subtypes:

### Binary Subtypes

The following table lists the valid values for the ``to.subtype``
field:

## Behavior

The following sections describe how to convert values to different
types.

.. _convert-to-binData:

### Convert to BinData

Starting in MongoDB 8.1, you can set the ``to`` field to ``binData`` if
you set the ``input`` field to one of the following types:

- ``int``
- ``long``
- ``double``

Starting in MongoDB 8.1, ``$convert`` returns an error when attempting
to convert between different binData subtypes. In MongoDB 8.0,
``$convert`` returns the original value and original subtype: no
conversion is performed. MongoDB versions before 8.0 don't have binData
conversion.

### Convert from numeric types to ``binData``:

When converting a numeric type to ``binData``:

- An ``int`` becomes a 4-byte ``binData``.
- A ``long`` becomes an 8-byte ``binData``.
- A ``double`` becomes an 8-byte ``binData``. 

The ``byteOrder`` of the numeric output defaults to "little", or the placement of
the least significant byte first. In contrast, "big" places the most significant
byte first.

Convert ``long`` to ``binData``:

**Input:**

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long/load-data.snippet.insert-long.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long/convert-long-to-bindata.snippet.convert-long-to-bindata.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

Convert ``long`` to ``binData`` with big-endian byte ordering:

**Input:**

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long-big-endian/load-data.snippet.insert-long-big-endian.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long-big-endian/convert-long-big-endian-to-bindata.snippet.convert-long-big-endian-to-bindata.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/long-big-endian/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

Convert ``double`` to ``binData``:

**Input:**

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/double/load-data.snippet.insert-double.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/double/convert-double-to-bindata.snippet.convert-double-to-bindata.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/double/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

Convert ``int`` to ``binData``:

**Input:**

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/int/load-data.snippet.insert-int.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/int/convert-int-to-bindata.snippet.convert-int-to-bindata.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/int/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

.. _convert-array-of-numeric-values-to-bindata:

Convert an array of numeric values to ``binData``:

This example shows how ``$convert`` converts arrays containing different types 
of numeric values into ``binData``.

**Input:**

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/array/load-data.snippet.insert-variants-array.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/array/convert-array-to-bindata.snippet.convert-array-to-bindata.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/array/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

.. _convert-object-to-bindata:

### Convert an object to ``binData``

.. versionadded:: 9.0

When the ``input`` field resolves to an object and the ``to`` field is
``binData``, ``$convert`` returns the raw BSON representation of the
object. The subtype of the returned ``binData`` value is ``0`` unless
you specify a different value in ``to.subtype``.

Because the output is the raw BSON of the object, the order of the
object's fields and the order of elements in its arrays both affect
the returned bytes.

``$convert`` validates the ``format``, ``byteOrder``, and ``base``
fields for this conversion, but these fields have no effect on the
output.

The following table shows object to ``binData`` conversion examples:

### Convert from string to BinData

MongoDB also supports conversions between ``binData`` and strings.

The following examples demonstrate how to convert strings to binData. 

> **Note:** 

   .. include:: /includes/convert-subtype.rst

.. _convert-to-array:

### Convert to Array

.. versionadded:: 8.3

The following table lists the input types that can be converted to an
array:

The following table lists some conversion of string to array examples:

.. _convert-bindata-to-array:

### Convert binData to Array

This example shows how ``$convert`` converts ``binData`` of different formats
into arrays containing values of their respective types:

**Input**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/bindata-to-array/variants/load-data.snippet.insert-bindata-variants.js
   :language: javascript
   :category: usage example

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/bindata-to-array/variants/convert-bindata-to-array-variants.snippet.convert-bindata-to-array-variants.js
   :language: javascript
   :category: usage example

**Output**:

code-examples/tested/command-line/mongosh/aggregation/expressions/convert/bindata-to-array/variants/output.sh
   :language: javascript
   :category: usage example
   :copyable: false

.. _convert-to-object:

### Convert to Object

.. versionadded:: 8.3

The following table lists the input types that can be converted to an
object:

The following table lists some conversion to object examples:

.. _convert-to-bool:

### Convert to Boolean

The following table lists the input types that can be converted to a
boolean:

.. |null-description| replace:: Returns the value specified for the ``onNull`` option. By default, returns null.

To learn more about data types in MongoDB, see `bson-types`.

The following table lists some conversion to boolean examples:

.. _convert-to-int:

### Convert to Integer

The following table lists the input types that can be converted to an
integer:

The following table lists some conversion to integer examples:

.. _convert-to-decimal:

### Convert to Decimal

The following table lists the input types that can be converted to a
decimal:

   * - Double
     - Returns double value as a decimal.

   * - Decimal
     - No-op. Returns the decimal.

   * - Integer

     - Returns the int value as a decimal.

   * - Long

     - Returns the long value as a decimal.

   * - String
     - Returns the numerical value of the string as a decimal.

       If you omit ``base`` or set to ``null``, the string value must
       be a valid base\ :sub:`10` decimal and fall within the
       minimum and maximum value for a decimal.

       If you specify ``base``, the string must only contain digits
       valid in that base. Prefixes, such as ``"0x"``, are not allowed.
       The resulting decimal must be within the minimum and maximum
       value for a decimal.

   * - Date

     - Returns the number of milliseconds since the epoch that
       corresponds to the date value.

The following table lists some conversion to decimal examples:

.. _convert-to-double:

### Convert to Double

The following table lists the input types that can be converted to a
double:

The following table lists some conversion to double examples:

.. _subnormal-numbers-parse-behavior-convert:

### Subnormal Numbers

Starting in MongoDB 8.3, the server is able to parse the full range of all 
representable double precision floating point numbers. This includes *subnormal 
numbers* where the most significant digit has leading zeroes and the exponent 
has the least possible value. For details, see `Subnormal Number 
<https://en.wikipedia.org/wiki/Subnormal_number>`_.

In earlier versions of MongoDB, the server returns an error when you try to 
parse these numbers. The following example raises an error in versions earlier 
than MongoDB 8.3:

```javascript
db.t.insertOne( { v: "7.08263e-317" } )

db.t.aggregate([
  {
    $project: {
      converted: {
        $convert: { input: "$v", to: "double" },
      }
    }
   }
])
```

This example fails with an error similar to the following:

```none
MongoServerError[ConversionFailure]: Executor error during aggregate command on namespace: test.t :: 
caused by :: Failed to parse number '7.08263e-317' in $convert with no onError value: Out of range
```

.. _convert-to-long:

### Convert to Long

The following table lists the input types that can be converted to a
long:

The following table lists some conversion to long examples:

   * - .. code-block:: javascript
          :copyable: false

          { input: "-2", to: "long" }

     - Long("-2")

   * - .. code-block:: javascript
          :copyable: false

          { input: "2.5", to: "long" }

     - Error

   * - .. code-block:: javascript
          :copyable: false

          { input: null, to: "long" }

     - null

   * - .. code-block:: javascript
          :copyable: false

          {
             input: Binary(Buffer.from("001000000", "hex"), 0),
             to: "long", 
             byteOrder: "big",
          }

     - Long("1048576")

.. _convert-to-date:

### Convert to Date

The following table lists the input types that can be converted to a
date:

The following table lists some conversion to date examples:

.. _convert-to-objectId:

### Convert to ObjectId

The following table lists the input types that can be converted to an
ObjectId:

The following table lists some conversion to date examples:

   * - Example
     - Results

   * - .. code-block:: javascript
          :copyable: false

          {
             input: "5ab9cbfa31c2ab715d42129e",
             to: "objectId"
          }

     - ObjectId("5ab9cbfa31c2ab715d42129e")

   * - .. code-block:: javascript
          :copyable: false

          {
             input: "5ab9cbfa31c2ab715d42129",
             to: "objectId"
          }

     - Error

.. _convert-to-string:

### Convert to String

The following table lists the input types that can be converted to a
string:

> **Note:** 

   When you specify ``base`` and the ``input`` is a numeric type,
   `$convert` returns the string representation of the
   integer value in that base. Base conversion for strings is only
   supported for integer values, otherwise `$convert`
   returns a conversion error unless you specify ``onError``.
        
The following table lists some conversion to string examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Base Conversion Example

Hexadecimal strings are a compact way to represent integers, and
many systems exchange identifiers as hexadecimal values. The
following example converts each movie's numeric ``imdb.id`` to a
hexadecimal string:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/convert/base-conversion/base-conversion.snippet.base-conversion.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/convert/base-conversion/base-conversion-output.sh
   :language: javascript
```

To convert a hexadecimal string back to an integer, pass the string
to ``$convert`` with ``base: 16`` and ``to: "int"``.

### Type Conversion Example

The following aggregation operation converts the ``imdb.rating``
field, which is a double in most documents but an empty string in
others, to a double. It also converts the ``metacritic`` field,
which is missing from some documents, to an integer. The
`$match` stage selects three movies that illustrate each
conversion outcome:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/convert/type-conversion/type-conversion.snippet.type-conversion.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/convert/type-conversion/type-conversion-output.sh
   :language: javascript
```

For ``The Danish Girl``, the empty string in ``imdb.rating`` cannot
convert to a double, so ``onError`` returns ``"Error"``. For
``Gertie the Dinosaur`` and ``The Danish Girl``, ``metacritic`` is
missing, so ``onNull`` returns ``0``.

> **Note:** 

   These examples use `mongosh`. The default types are
   different in the legacy `mongo` shell.

## Learn More

- Convert a value to an array with `$toArray`
- Convert a string to an object with `$toObject`
- Convert a value to a boolean with `$toBool`
- Convert a value to an integer with `$toInt`
- Convert a value to a decimal with `$toDecimal`
- Convert a value to a double with `$toDouble`
- Convert a value to a long with `$toLong`
- Convert a value to a date with `$toDate`
- Convert a value to an ObjectId with `$toObjectId`
- Convert a value to a string with `$toString`
- Convert a date string to a date object with `$dateFromString`
- Convert a date object to a string with `$dateToString`
