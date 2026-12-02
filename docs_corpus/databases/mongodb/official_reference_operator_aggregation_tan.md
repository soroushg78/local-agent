==========================

# $tan (expression operator)

.. expression:: $tan 

   Returns the tangent of a value that is measured in radians.

   `$tan` has the following syntax:

   .. code-block:: javascript

      { $tan: <expression> }

   `$tan` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number. If the
   expression returns a value in degrees, use the
   `$degreesToRadians` operator to convert the
   result to radians.

   By default `$tan` returns values as a ``double``. 
   `$tan` can also return values as a
   `128-bit decimal`
   as long as the ``<expression>`` resolves to a 128-bit decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the argument resolves to a value of ``null`` or refers to a field
that is missing, `$tan` returns ``null``. If the
argument resolves to ``NaN``, `$tan` returns ``NaN``.
If the argument resolves to negative or positive infinity, 
`$tan` throws an error.

## Example
