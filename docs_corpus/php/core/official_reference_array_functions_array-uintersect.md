## array_uintersect

Computes the intersection of arrays, compares data by a callback function

```php
arrayarray_uintersect arrayarray arrayarrays callablevalue_compare_func
```

Computes the intersection of arrays, compares data by a callback function.

array The first array. arrays Arrays to compare against. value_compare_func

Returns an array containing all the values of array that are present in all the arguments.

array_uintersect example <?php $array1 = array("a" => "green", "b" => "brown", "c" => "blue", "red"); $array2 = array("a" => "GREEN", "B" => "brown", "yellow", "red"); print_r(array_uintersect($array1, $array2, "strcasecmp")); ?> Array ( [a] => green [b] => brown [0] => red )

array_intersect array_intersect_assoc array_uintersect_assoc array_uintersect_uassoc
