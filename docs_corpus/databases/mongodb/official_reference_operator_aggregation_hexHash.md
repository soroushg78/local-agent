=================================

# $hexHash (aggregation expression)

## Definition

.. versionadded:: 8.3

.. expression:: $hexHash

   Generates and returns an uppercase hexadecimal string
   representation of a hash value from a UTF-8 string or binary
   data (:bsontype:`BinData <Binary>`). To get binary data instead
   of a hexadecimal string, use `$hash`.

## Syntax

``$hexHash`` has the following syntax:

```javascript
{
   $hexHash: {
      input: <expression>,
      algorithm: <string>
   }
}
```

## Behavior

``$hexHash`` returns an uppercase hexadecimal string. The length of
the output depends on the algorithm:

If ``input`` resolves to ``null`` or undefined, or refers to a
missing field, ``$hexHash`` returns ``null``.

If ``input`` resolves to a type other than a UTF-8 string or
:bsontype:`BinData <Binary>`, ``$hexHash`` returns an error.

If ``algorithm`` is not one of the accepted values, ``$hexHash``
returns an error.

> **Note:** 

   MD5 is not a cryptographically secure algorithm and is not
   suitable for security-sensitive applications. If you are
   hashing sensitive data, use ``"sha256"`` instead.

   MD5 is also disabled in FIPS mode. If your deployment runs
   with FIPS mode enabled, use ``"sha256"`` or ``"xxh64"``
   instead.

## Examples

The following examples use a collection named ``files`` with
this document:

code-examples/tested/command-line/mongosh/aggregation/expressions/hexHash/hash-field-value/load-data.js
   :language: javascript
   :category: usage example

### Hash a Field Value

The following example computes the SHA-256 hexadecimal hash of
the ``filename`` field:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/hexHash/hash-field-value/hash-field-value.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/hexHash/hash-field-value/output.sh
   :language: javascript
```

The ``hexHash`` field contains the SHA-256 hash as a 64-character
uppercase hexadecimal string. To use a different algorithm, change
the ``algorithm`` value. For example, ``"xxh64"`` produces a
16-character string.

### Null or Missing Input

If ``input`` is ``null``, or ``input`` refers to a missing field,
``$hexHash`` returns ``null``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/hexHash/null-missing/null-missing.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/hexHash/null-missing/output.sh
   :visible: true
   :language: javascript
```

## Learn More

- `$hash`
- `$toHashedIndexKey`
- `$convert`
