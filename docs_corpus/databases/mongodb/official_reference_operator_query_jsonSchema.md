======================================

# $jsonSchema (query predicate operator)

## Definition

.. query:: $jsonSchema

   The ``$jsonSchema`` operator matches documents that satisfy
   the specified JSON Schema.

## Syntax

The ``$jsonSchema`` operator expression has the following syntax:

```javascript
{ $jsonSchema: <JSON Schema object> }
```

Where the JSON Schema object is formatted according to `draft 4 of
the JSON Schema standard
<https://tools.ietf.org/html/draft-zyp-json-schema-04>`_.

```javascript
{ <keyword1>: <value1>, ... }
```

For example:

```javascript
{
  $jsonSchema: {
     required: [ "name", "major", "gpa", "address" ],
     properties: {
        name: {
           bsonType: "string",
           description: "must be a string and is required"
        },
        address: {
           bsonType: "object",
           required: [ "zipcode" ],
           properties: {
               "street": { bsonType: "string" },
               "zipcode": { bsonType: "string" } 
           }
        }
     }
  }
}
```

## JSON Schema

MongoDB supports draft 4 of JSON Schema, including `core specification
<https://tools.ietf.org/html/draft-zyp-json-schema-04>`_ and `validation
specification
<https://tools.ietf.org/html/draft-fge-json-schema-validation-00>`_,
with some differences. For details, see `jsonSchema-extension` and
`json-schema-omission`.

For more information about JSON Schema, see the `official website
<http://json-schema.org/>`__.

.. _jsonSchema-keywords:

### Available Keywords

You can specify the following keywords in your JSON Schema.

> **Note:** 

   MongoDB implements a subset of keywords available in JSON Schema.
   For a complete list of omissions, see `json-schema-omission`.

.. _jsonSchema-extension:

### Extensions

MongoDB's implementation of JSON Schema includes the addition of the ``bsonType``
keyword, which allows you to use all :term:`BSON` types in the
``$jsonSchema`` operator. ``bsonType`` accepts the same string aliases used
for the `$type` operator.

.. _json-schema-omission:

### Omissions

The following are not supported in MongoDB's implementation of JSON Schema:

- `Hypertext definitions <https://tools.ietf.org/html/draft-luff-json-hyper-schema-00>`_
  in draft 4 of the JSON Schema spec.

- The keywords:

  - ``$ref``

  - ``$schema``

  - ``default``

  - ``definitions``

  - ``format``

  - ``id``

- The ``integer`` type. You must use the :term:`BSON` type ``int`` or ``long``
  with the ``bsonType`` keyword.

- Hypermedia and linking properties of JSON Schema, including the use of
  JSON References and JSON Pointers.

- Unknown keywords.

## Examples

For examples using ``$jsonSchema``, see the following pages:

- `schema-validation-json`
- `use-json-schema-query-conditions`
