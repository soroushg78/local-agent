## array_uintersect_uassoc

Computes the intersection of arrays with additional index check, compares data and indexes by separate callback functions

```php
arrayarray_uintersect_uassoc arrayarray1 arrayarrays callablevalue_compare_func callablekey_compare_func
```

Computes the intersection of arrays with additional index check, compares data and indexes by separate callback functions.

array1 The first array. arrays Further arrays. value_compare_func key_compare_func Key comparison callback function.

Returns an array containing all the values of array1 that are present in all the arguments.

array_uintersect_uassoc example <?php $array1 = array("a" => "green", "b" => "brown", "c" => "blue", "red"); $array2 = array("a" => "GREEN", "B" => "brown", "yellow", "red"); print_r(array_uintersect_uassoc($array1, $array2, "strcasecmp", "strcasecmp")); ?> Array ( [a] => green [b] => brown )

array_uintersect array_intersect_assoc array_intersect_uassoc array_uintersect_assoc
