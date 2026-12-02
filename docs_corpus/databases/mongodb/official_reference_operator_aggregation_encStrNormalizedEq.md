.. _qe-encstrnormalizedeq:

# $encStrNormalizedEq (expression operator)

## Definition

.. versionadded:: 8.2

.. |command| replace:: ``$encStrNormalizedEq``

> **Note:** 

   The |command| aggregation operator is only for encrypted fields in
   collections with `{+qe+}` enabled. For
   unencrypted fields, use `Text Search` operators to match
   substrings.

.. expression:: $encStrNormalizedEq

   Returns ``true`` if a :term:`normalized string` value matches the
   :term:`normalized string` version of the specified string. The queried field
   must have `substring queries enabled`, and the
   length of the query string must be between the configured minimum and
   maximum number of characters, inclusive. 
   
   .. note::
      
      This operator must operate on a text search index.

   The `$encStrNormalizedEq` expression has the following
   `operator expression syntax`:

   .. code-block:: javascript

      { $encStrNormalizedEq: { input: ’$fieldname’, string: <target search key> } }

## Behavior

- Case sensitivity and diacritical mark sensitivity are determined by the
  configuration of the associated text search index.

- Searches match whitespace characters.
- Line breaks aren't considered when matching.
- Tokenization delimiters aren't supported.

## Example

Consider the character é, which can be represented two ways:

- One code point, ``U+00E9`` (Latin small letter E with acute)
- Two code points, ``U+0065`` (Latin small letter E) followed by ``U+0301``
  (combining acute accent)

When comparing these two different representations of the name Béatrice:

- Using `$eq` evaluates to ``false``, because the binary 
  representations are different.
- Using ``$encStrNormalizedEq`` evaluates to ``true``, regardless of the
  :parameter:`diacriticSensitive` setting, because the operator normalizes both
  strings prior to comparing them.

In `~bin.mongosh`:

```shell
db.collection('MyCollection').aggregate([
   {
      $match: {
         $expr: {
            $encStrNormalizedEq: {
               input: '$employeeLastName',
               string: 'Béatrice'
            }
         }
      }
   }
])
```
