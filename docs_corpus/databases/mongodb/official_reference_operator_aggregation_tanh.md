===========================

# $tanh (expression operator)

.. expression:: $tanh 

   Returns the hyperbolic tangent of a value that is measured in
   radians.

   `$tanh` has the following syntax:

   .. code-block:: javascript

      { $tanh: <expression> }

   `$tanh` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number, measured in
   radians. If the expression returns a value in degrees, use the
   `$degreesToRadians` operator to convert the value to
   radians.

   By default `$tanh` returns values as a ``double``.
   `$tanh` can also return values as a :ref:`128-bit decimal
   <shell-type-decimal>` if the ``<expression>`` resolves to a 128-bit
   decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the input argument resolves to a value of ``null`` or refers to a
field that is missing, `$tanh` returns ``null``. If the
argument resolves to ``NaN``, `$tanh` returns ``NaN``. If
the argument resolves to negative or positive ``Infinity``,
`$tanh` returns ``-1`` or ``1`` respectively.

## Example
