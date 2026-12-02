=============================

# $substr (expression operator)

## Definition

.. expression:: $substr
   
   .. deprecated:: 3.4

      `$substr` is now an alias for
      `$substrBytes`.
   
   Returns a substring of a string, starting at a specified index
   position and including the specified number of characters. The index
   is zero-based.

   `$substr` has the following syntax:

   .. code-block:: javascript

      { $substr: [ <string>, <start>, <length> ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>` as long as the first argument
   resolves to a string, and the second and third arguments resolve to
   integers. For more information on expressions, see
   `aggregation-expressions`.

## Behavior

If ``<start>`` is a negative number, `$substr` returns an
empty string ``""``.

If ``<length>`` is a negative number, `$substr` returns a
substring that starts at the specified index and includes the rest of
the string.

.. |exp-has| replace:: `$substr` only has

|exp-has| a well-defined behavior for strings of ASCII characters.

## Example

The following example uses the ``movies`` collection from the :ref:`sample_mflix
sample dataset <sample-mflix>`.  For details on how to load this dataset into
your deployment, see `Load the sample dataset`.

This aggregation operation uses the `$substr`
operator to separate the ``title`` value into a ``titleStart`` and a
``titleRest``. The second expression uses a negative ``<length>`` to
return the characters from index ``3`` to the end of the string:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/substr/substr-title.snippet.substr-title.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/substr/substr-title-output.sh
   :language: javascript
```
