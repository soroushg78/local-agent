===========================

# $cosh (expression operator)

.. expression:: $cosh 

   Returns the hyperbolic cosine of a value that is measured in radians.

   `$cosh` has the following syntax:

   .. code-block:: javascript

      { $cosh: <expression> }

   `$cosh` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number, measured in
   radians. If the expression returns a value in degrees, use the
   `$degreesToRadians` operator to convert the value to
   radians.

   By default `$cosh` returns values as a ``double``.
   `$cosh` can also return values as a :ref:`128-bit decimal
   <shell-type-decimal>` if the ``<expression>`` resolves to a 128-bit
   decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the input argument resolves to a value of ``null`` or refers to a
field that is missing, `$cosh` returns ``null``. If the
argument resolves to ``NaN``, `$cosh` returns ``NaN``. If
the argument resolves to negative or positive ``Infinity``,
`$cosh` returns positive ``Infinity``.

## Example
