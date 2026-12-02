## array_keys

Return all the keys or a subset of the keys of an array

```php
arrayarray_keys arrayarray
```

```php
arrayarray_keys arrayarray mixedfilter_value boolstrict`false`
```

array_keys returns the keys, numeric and string, from the array.

If a filter_value is specified, then only the keys for that value are returned. Otherwise, all the keys from the array are returned.

array An array containing keys to return. filter_value If specified, then only keys containing this value are returned. strict Determines if strict comparison (===) should be used during the search.

Returns an array of all the keys in array.

array_keys example <?php $array = array(0 => 100, "color" => "red"); print_r(array_keys($array)); $array = array("blue", "red", "green", "blue", "blue"); print_r(array_keys($array, "blue")); $array = array("color" => array("blue", "red", "green"), "size" => array("small", "medium", "large")); print_r(array_keys($array)); ?> Array ( [0] => 0 [1] => color ) Array ( [0] => 0 [1] => 3 [2] => 4 ) Array ( [0] => color [1] => size )

array_values array_combine array_key_exists array_search
