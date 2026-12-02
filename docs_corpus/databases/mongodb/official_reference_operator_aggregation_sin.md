===========================

# $sin  (expression operator)

## Definition

.. expression:: $sin 

   Returns the sine of a value that is measured in radians.

   `$sin` has the following syntax:

   .. code-block:: javascript

      { $sin: <expression> }

   `$sin` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number. If the
   expression returns a value in degrees, use the
   `$degreesToRadians` operator to convert the
   result to radians.

   By default `$sin` returns values as a ``double``. 
   `$sin` can also return values as a
   `128-bit decimal`
   as long as the ``<expression>`` resolves to a 128-bit decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the argument resolves to a value of ``null`` or refers to a field
that is missing, `$sin` returns ``null``. If the
argument resolves to ``NaN``, `$sin` returns ``NaN``.
If the argument resolves to negative or positive infinity, 
`$sin` throws an error.

## Example
