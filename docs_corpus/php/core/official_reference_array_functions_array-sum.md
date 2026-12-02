## array_sum

Calculate the sum of values in an array

```php
intfloatarray_sum arrayarray
```

array_sum returns the sum of values in an array.

array The input array.

Returns the sum of values as an integer or float; 0 if the array is empty.

8.3.0 Now emits E_WARNING when array values cannot be converted to or `float`. Previously `array`s and `object`s where ignored whilst every other value was cast to . Moreover, objects that define a numeric cast (e.g. GMP) are now cast instead of ignored.

array_sum examples <?php $a = array(2, 4, 6, 8); echo "sum(a) = " . array_sum($a) . "\n"; $b = array("a" => 1.2, "b" => 2.3, "c" => 3.4); echo "sum(b) = " . array_sum($b) . "\n"; ?> sum(a) = 20 sum(b) = 6.9
