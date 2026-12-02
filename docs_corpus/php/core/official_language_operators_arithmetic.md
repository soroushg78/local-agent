## Arithmetic Operators

Remember basic arithmetic from school? These work just like those.

## Arithmetic Operators

The division operator / returns a float value unless the two operands are int (or numeric strings which are type juggled to int) and the numerator is a multiple of the divisor, in which case an integer value will be returned. For integer division, see intdiv.

Operands of modulo are converted to int before processing. For floating-point modulo, see fmod.

The result of the modulo operator % has the same sign as the dividend — that is, the result of $a % $b will have the same sign as $a. For example: The Modulo Operator <?php var_dump(5 % 3); var_dump(5 % -3); var_dump(-5 % 3); var_dump(-5 % -3); ?> int(2) int(2) int(-2) int(-2)

Math functions
