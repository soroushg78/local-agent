.. _qe-create-encryption-schema:

# Create an {+enc-schema-title+}

## About this Task

To make encrypted fields queryable, create an :term:`{+enc-schema+}`. 
This schema defines which fields are queryable, and which
query types are permitted. For more information, see
`qe-fundamentals-encrypt-query`.

> **Note:** 

   {+qe+} supports equality, range, prefix, suffix, and substring
   queries. You can configure a field for only one of the equality
   or range query types. You can enable both ``prefix`` and ``suffix``
   on the same field, but you can't combine ``substring`` with another
   query type.

## Before you Begin

When you make encrypted fields queryable, consider performance and
security. For details on how each configuration option affects these,
see `qe-field-configuration`.

To estimate the storage that prefix, suffix, and substring queries
require before you configure them, see
`qe-estimate-storage-impact`.

.. _qe-encryption-schema-field-reference:

## Field Reference

You can configure encryption for each field in the ``fields`` array of
your ``encryptedFieldsObject``.
The following table describes the available subfields:

.. _qe-specify-fields-for-encryption:

.. _qe-enable-substring-queries:

## Steps

.. procedure::
   :style: normal

   .. step:: Create the {+enc-schema+}.

      Include an ``encryptedFieldsObject`` with a nested ``fields`` array:

      .. code-block:: javascript

         const encryptedFieldsObject = {
            fields: []
         }
   
   .. step:: Specify fields to encrypt.

      a. Add the ``path`` and ``bsonType`` strings to a document
         within the fields array:

         .. code-block:: javascript
            :emphasize-lines: 4, 5

            const encryptedFieldsObject = {
               fields: [
                  {
                     path: "myDocumentField",
                     bsonType: "int"
                  }
               ]
            }

         .. important::

            You can specify any field for encryption except the
            ``_id`` field.

      #. Optionally, set a ``keyId`` field with the {+dek-abbr+} ID.

         .. important::
         
            Key IDs must be unique, otherwise the server returns an error.
         
         By configuring ``AutoEncryptionSettings`` on the client, you can use
         the ``createEncryptedCollection`` helper method to create keys
         automatically.

         .. code-block:: javascript
            :emphasize-lines: 4

            {
               path: "myDocumentField",
               bsonType: "int",
               keyId: "<unique data encryption key>"
            }

   .. step:: Enable equality queries on desired fields.
      
      This enables querying with the `$eq`, `$ne`, `$in`, 
      and `$nin` operators.

      .. _qe-enable-queries:

      Add the ``queries`` object and set ``queryType`` to ``"equality"``:

      .. code-block:: javascript
         :emphasize-lines: 4

         {
            path: "myDocumentField",
            bsonType: "int",
            queries: { queryType: "equality" }
         }

   .. step:: Enable range queries on desired fields.
      
      This enables querying with the `$lt`, `$lte`, `$gt`, and `$gte` operators.

      For details on how the following options affect security and performance, see `qe-field-configuration`.

      a. Add the ``queries`` object and set ``queryType`` to ``"range"``:
            
         .. code-block:: javascript
            :emphasize-lines: 4

            {
               path: "myDocumentRangeField",
               bsonType: "int",
               queries: { queryType: "range" }
            }
      
      #. Set the following fields:
      
         .. list-table::
            :header-rows: 1
            :widths: 20 30 50

            * - Field
              - Type
              - Description
            
            * - `min and max`
              - Same as field ``bsonType``
              - Required if ``bsonType`` is ``decimal`` or
                ``double``. Optional but highly recommended if it is ``int``,
                ``long``, or ``date``. Defaults to the minimum and maximum
                values of the ``bsonType``.
                
                When possible, specifying bounds on a query improves 
                performance. If querying values outside of these inclusive 
                bounds, MongoDB returns an error.
         
         .. code-block:: javascript
            :emphasize-lines: 5-6

            {
               path: "myDocumentRangeField",
               bsonType: "int",
               queries: { queryType: "range",
                          min: 0,
                          max: 1200
               }
            }

   .. step:: Enable prefix, suffix, or substring queries on desired fields.

      These query types are for ``string`` fields only. You can enable both
      ``prefix`` and ``suffix`` on the same field, but can't
      enable either if using ``substring``.

      - ``prefix`` queries enable the `$encStrStartsWith`
        and `$encStrNormalizedEq` aggregation expressions.
      - ``suffix`` queries enable the `$encStrEndsWith` 
        and `$encStrNormalizedEq` aggregation expressions.
      - ``substring`` queries enable the `$encStrContains`
        and `$encStrNormalizedEq` aggregation expressions.

      a. Add the ``queries`` object and set ``queryType`` to 
         ``"prefix"``, ``"suffix"``, or ``"substring"``:
                  
         .. code-block:: javascript
            :emphasize-lines: 4

            {
               path: "myDocumentStringField",
               bsonType: "string",
               queries: { queryType: "substring" }
            }
            
      #. Set the following fields.

         For details on how they affect security and performance, see 
         `qe-field-configuration`.
      
         .. list-table::
            :header-rows: 1
            :widths: 20 30 50

            * - Field
              - Type
              - Description
              
            * - :parameter:`strMaxLength`
              - integer
              - ``substring`` queries only. The maximum allowed length
                for a substring-indexed field.

            * - :parameter:`strMinQueryLength`
              - integer
              - The minimum allowed prefix/suffix/substring length to query.

            * - :parameter:`strMaxQueryLength`
              - integer
              - The maximum allowed prefix/suffix/substring length to query.

                :gold:`IMPORTANT:` This setting strongly impacts query
                performance. Limit it whenever possible.

            * - :parameter:`caseSensitive`
              - Boolean
              - Optional. Whether queries are case-sensitive. Defaults to
                ``true``.
              
            * - :parameter:`diacriticSensitive`
              - Boolean
              - Optional. Whether queries are diacritic-sensitive. Defaults to
                ``true``.

         .. code-block:: javascript
            :emphasize-lines: 6-9

            {
               path: "myDocumentStringField",
               bsonType: "string",
               queries: {
                  "queryType": "substring",
                  "strMaxLength": 30,
                  "strMinQueryLength": 1,
                  "strMaxQueryLength": 20,
                  "caseSensitive": false
               }
            }

## Example

This example shows how to create an {+enc-schema+} for hospital data.

Consider the following document that contains personally identifiable information
(PII), credit card information, and sensitive medical information:

```json
{
   "firstName": "Jon",
   "lastName": "Snow",
   "patientId": 12345187,
   "address": "123 Cherry Ave",
   "medications": [
      "Adderall",
      "Lipitor"
   ],
   "patientInfo": {
      "ssn": "921-12-1234",
      "billing": {
            "type": "visa",
            "number": "1234-1234-1234-1234"
      }
   }
}
```

To ensure the PII and sensitive medical information stays secure, this 
{+enc-schema+} adds the relevant fields:

```javascript
const encryptedFieldsObject = {
   fields: [
      {
         path: "patientId",
         bsonType: "int"
      },
      {
         path: "patientInfo.ssn",
         bsonType: "string"
      },
      {
         path: "medications",
         bsonType: "array"
      },
      {
         path: "patientInfo.billing",
         bsonType: "object"
      }
   ]
}
```

Adding the ``queries`` property makes the ``patientId`` and
``patientInfo.ssn`` fields queryable. This example enables equality queries:

```javascript
const encryptedFieldsObject = {
   fields: [
      {
         path: "patientId",
         bsonType: "int",
         queries: { queryType: "equality" }
      },
      {
         path: "patientInfo.ssn",
         bsonType: "string",
         queries: { queryType: "equality" }
      },
      {
         path: "medications",
         bsonType: "array"
      },
      {
         path: "patientInfo.billing",
         bsonType: "object"
      },
   ]
}
```
