.. _qe-encstrstartswith:

# $encStrStartsWith (expression operator)

## Definition

.. versionadded:: 8.2

.. |command| replace:: ``$encStrStartsWith``

> **Note:** 

   The |command| aggregation operator is only for encrypted fields in
   collections with `{+qe+}` enabled. For
   unencrypted fields, use `Text Search` operators to match
   substrings.

.. expression:: $encStrStartsWith

   Returns ``true`` if the first characters of a string value match the specified string. 
   The queried field must have :ref:`prefix queries enabled
   <qe-encryption-schema>`, and the length of the query string must be between
   the configured minimum and maximum number of characters, inclusive.

   By default, strings must match case and diacritical marks. 
   
   - Set :parameter:`caseSensitive` to ``false`` in the encryption schema for
     case-insensitive matching.
   
   - Set :parameter:`diacriticSensitive` to ``false`` in the encryption schema
     to disregard diacritic variations when matching.

   The `$encStrStartsWith` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $encStrStartsWith: { input: ’$fieldname’, prefix: <target search key> } }

## Behavior

- Searches match whitespace characters.
- Line breaks aren't considered when matching.
- Tokenization delimiters aren't supported.

## Example

In `~bin.mongosh`:

```shell
db.collection('MyCollection').aggregate([
   {
      $match: {
         $expr: {
            $encStrStartsWith: {
               input: '$employeeFirstName',
               prefix: 'Sam'
            }
         }
      }
   }
])
```
