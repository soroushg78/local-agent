============================

# $atan2 (expression operator)

.. expression:: $atan2 

   Returns the inverse tangent (arc tangent) of ``y / x``,
   where ``y`` and ``x`` are the first and second values passed to the
   expression respectively.

   `$atan2` has the following syntax:

   .. code-block:: javascript

      { $atan2: [ <expression 1>, <expression 2> ] }

   `$atan2` takes any valid :ref:`expression
   <aggregation-expressions>` that resolves to a number.

   `$atan2` returns values in radians. Use
   `$radiansToDegrees` operator to convert the output value
   from radians to degrees.

   By default `$atan2` returns values as a ``double``. 
   `$atan2` can also return values as a
   `128-bit decimal`
   as long as the ``<expression>`` resolves to a 128-bit decimal value. 

   For more information on expressions, see 
   `aggregation-expressions`.

## Behavior

### ``null`` and ``NaN``

If either argument given to ``$atan2`` is ``null``, the expression returns
``null``.  If either argument is ``NaN``, the expression returns ``NaN``.
If one argument is ``null`` and the other is ``NaN``, the expression returns
``null``.

## Example
