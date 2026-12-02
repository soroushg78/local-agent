## array_product

Calculate the product of values in an array

```php
intfloatarray_product arrayarray
```

array_product returns the product of values in an array.

array The array.

Returns the product as an integer or float.

8.3.0 Now emits E_WARNING when array values cannot be converted to or `float`. Previously `array`s and `object`s where ignored whilst every other value was cast to . Moreover, objects that define a numeric cast (e.g. GMP) are now cast instead of ignored.

array_product examples <?php $a = array(2, 4, 6, 8); echo "product(a) = " . array_product($a) . "\n"; echo "product(array()) = " . array_product(array()) . "\n"; ?> product(a) = 384 product(array()) = 1
