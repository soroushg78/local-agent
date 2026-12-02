.. _qe-encstrcontains:

# $encStrContains (expression operator)

## Definition

.. versionadded:: 8.2

.. |command| replace:: ``$encStrContains``

> **Note:** 

   The |command| aggregation operator is only for encrypted fields in
   collections with `{+qe+}` enabled. For
   unencrypted fields, use `Text Search` operators to match
   substrings.

.. expression:: $encStrContains

   Returns ``true`` if a subset of characters in a string value match the
   characters in the specified string. The queried field must have
   `substring queries enabled`, and the length of
   the query string must be between the configured minimum and maximum number
   of characters, inclusive.

   By default, strings must match case and diacritical marks. 
   
   - Set :parameter:`caseSensitive` to ``false`` in the encryption schema for
     case-insensitive matching.
   
   - Set :parameter:`diacriticSensitive` to ``false`` in the encryption schema
     to disregard diacritic variations when matching.

   The `$encStrContains` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $encStrContains: { input: ’$fieldname’, substring: <target search key> } }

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
            $encStrContains: {
               input: '$employeeLastName',
               substring: 'earso'
            }
         }
      }
   }
])
```

To match multiple fields:

```shell
db.collection('MyCollection').aggregate([
   {
      $match: {
         $expr: {
            $and: [
               {
                  $encStrContains: {
                     input: '$employeeLastName',
                     substring: 'earso'
                  }
               },
               {
                  $encStrContains: {
                     input: '$employeeFirstName',
                     substring: 'John'
                  }
               }
            ]
         }
      }
   }
])
```
