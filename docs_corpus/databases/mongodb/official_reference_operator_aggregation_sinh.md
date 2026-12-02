============================

# $sinh  (expression operator)

.. expression:: $sinh 

   Returns the hyperbolic sine of a value that is measured in radians.

   `$sinh` has the following syntax:

   .. code-block:: javascript

      { $sinh: <expression> }

   `$sinh` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number, measured in
   radians. If the expression returns a value in degrees, use the
   `$degreesToRadians` operator to convert the value to
   radians.

   By default `$sinh` returns values as a ``double``.
   `$sinh` can also return values as a :ref:`128-bit decimal
   <shell-type-decimal>` if the ``<expression>`` resolves to a 128-bit
   decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null``, ``NaN``, and ``+/- Infinity``

If the input argument resolves to a value of ``null`` or refers to a
field that is missing, `$sinh` returns ``null``. If the
argument resolves to ``NaN``, `$sinh` returns ``NaN``. If
the argument resolves to negative or positive ``Infinity``,
`$sinh` returns negative or positive ``Infinity``
respectively.

## Example
