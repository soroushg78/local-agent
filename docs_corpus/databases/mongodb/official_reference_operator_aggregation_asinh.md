============================

# $asinh (expression operator)

.. expression:: $asinh 

   Returns the inverse hyperbolic sine (hyperbolic arc sine) of
   a value.

   `$asinh` has the following syntax:

   .. code-block:: javascript

      { $asinh: <expression> }

   `$asinh` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number.

   `$asinh` returns values in radians. Use
   `$radiansToDegrees` operator to convert the output value
   from radians to degrees.

   By default `$asinh` returns values as a ``double``. 
   `$asinh` can also return values as a
   `128-bit decimal`
   as long as the ``<expression>`` resolves to a 128-bit decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the argument resolves to a value of ``null`` or refers to a field
that is missing, `$asinh` returns ``null``. If the
argument resolves to ``NaN``, `$asinh` returns ``NaN``.
If the argument resolves to negative or positive infinity, 
`$asinh` returns negative or positive infinity respectively.

## Example
