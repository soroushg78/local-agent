.. _schema-validation-json:
.. _doc-insert-schema-validation:

# Specify JSON Schema Validation

.. dismissible-skills-card::
   :skill: Advanced Schema Patterns & Antipatterns
   :url: https://learn.mongodb.com/skills?openTab=data%20modeling

JSON Schema is a vocabulary that lets you annotate and validate JSON
documents. Use JSON Schema to specify validation rules for your fields
in a human-readable format.

## Context

MongoDB supports draft 4 of JSON Schema, including `core specification
<https://tools.ietf.org/html/draft-zyp-json-schema-04>`_ and `validation
specification
<https://tools.ietf.org/html/draft-fge-json-schema-validation-00>`_,
with some differences. For details, see `jsonSchema-extension` and
`json-schema-omission`.

For more information about JSON Schema, see the `official website
<http://json-schema.org/>`__.

## Restrictions

You can't specify schema validation for:

- Collections in the ``admin``, ``local``, and ``config`` databases

- `System collections`

If you have `{+csfle+}` or :ref:`{+qe+} 
<qe-manual-feature-qe>` enabled on a collection, validation is
subject to the following restrictions:

* For {+csfle-abbrev+}, when running `collMod`, the 
  `libmongocrypt` library prefers the JSON
  `{+enc-schema+}` specified in the
  command. This preference enables setting a schema on a collection that
  does not yet have one.

* For {+qe+}, any JSON schema that includes an encrypted field results in a
  query analysis error.

## Steps

In this example, you create a ``students`` collection with validation
rules and observe the results after you attempt to insert an invalid
document.

.. procedure::

   .. step:: Connect to your MongoDB deployment.

      To connect to a local MongoDB instance or {+atlas+} deployment
      using `~bin.mongosh`, see
      :mongosh:`Connect to a Deployment </connect>` or
      :atlas:`Connect via mongosh </mongo-shell-connection/>`.

   .. step:: Create a collection with validation.

      In `~bin.mongosh`, run the following command to 
      create a ``students`` collection and use the 
      `$jsonSchema` operator to set schema validation rules:

      .. include:: /includes/schema-validation/json-schema-example.rst

      .. tip:: Clarify Rules with Title and Description Fields

         Use ``title`` and ``description`` fields to explain validation
         rules that aren't immediately clear. When a document fails
         validation, MongoDB includes these fields in the error output.

   .. step:: Insert a valid document.
    
      If you change the ``gpa`` field value to a ``double`` type, the 
      insert operation succeeds. Run the following command to
      insert the valid document:

      .. literalinclude:: /code-examples/tested/command-line/mongosh/core/schema-validation/specify-json-schema/insert-valid-document.snippet.insert-valid-document.js
         :language: javascript
         :emphasize-lines: 5
         :category: usage example

      .. note::

         If you attempt to insert an invalid document, MongoDB returns an error.

   .. step:: Query for the valid document.

      To confirm that you've successfully inserted the document, run
      the following command to query the ``students`` collection:

      .. io-code-block::
         :copyable: true

         .. input:: /code-examples/tested/command-line/mongosh/core/schema-validation/specify-json-schema/find-students.snippet.find-students.js
            :language: javascript

         .. output:: /code-examples/tested/command-line/mongosh/core/schema-validation/specify-json-schema/find-students-output.sh
            :language: javascript

      .. tip:: 
          
         If you're connected to an Atlas deployment, you can also 
         :atlas:`view and filter for the document in the Atlas UI 
         </atlas-ui/documents/#view--filter--and-sort-documents>`.

## Additional Information

You can combine JSON Schema validation with :ref:`query operator
validation <schema-validation-query-expression>`.

For example, consider a ``sales`` collection with this schema
validation:

```javascript
db.createCollection("sales", {
  validator: {
    "$and": [
      // Validation with query operators
      {
        "$expr": {
          "$lt": ["$lineItems.discountedPrice", "$lineItems.price"]
        }
      },
      // Validation with JSON Schema
      {
        "$jsonSchema": {
          "properties": {
            "items": { "bsonType": "array" }
          }
         }
       }
     ]
   }
 }
```

  )

The preceding validation enforces these rules for documents in the
``sales`` collection:

- ``lineItems.discountedPrice`` must be less than ``lineItems.price``.
  This rule uses the `$lt` operator.

- The ``items`` field must be an array. This rule uses
  `$jsonSchema`.

## Learn More

- For a complete list of allowed JSON Schema keywords, see
  `jsonSchema-keywords`.

- To restrict what values a certain field can contain, see
  `schema-allowed-field-values`.

- To avoid issues with JSON Schema validation, see
  `json-schema-tips`.

.. toctree::
   :titlesonly:

   Specify Field Values </core/schema-validation/specify-json-schema/specify-allowed-field-values>
   Best Practices </core/schema-validation/specify-json-schema/json-schema-tips>
