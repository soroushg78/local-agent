## array_merge

Merge one or more arrays

```php
arrayarray_merge arrayarrays
```

Merges the elements of one or more arrays together so that the values of one are appended to the end of the previous one. It returns the resulting array.

If the input arrays have the same string keys, then the later value for that key will overwrite the previous one. If, however, the arrays contain numeric keys, the later value will not overwrite the original value, but will be appended.

Values in the input arrays with numeric keys will be renumbered with incrementing keys starting from zero in the result array.

arrays Variable list of arrays to merge.

Returns the resulting array. If called without any arguments, returns an empty `array`.

As of PHP 8.0.0, a TypeError is thrown if any argument is not an array. Prior to PHP 8.0.0, an E_WARNING was emitted and `null` was returned instead.

8.0.0 Now throws a TypeError if any argument is not an array. Previously, an E_WARNING was raised and `null` was returned. 7.4.0 This function can now be called without any parameter. Formerly, at least one parameter has been required.

array_merge example <?php $array1 = ["color" => "red", 2, 4]; $array2 = ["a", "b", "color" => "green", "shape" => "trapezoid", 4]; $result = array_merge($array1, $array2); print_r($result); Array ( [color] => green [0] => 2 [1] => 4 [2] => a [3] => b [shape] => trapezoid [4] => 4 )

Simple array_merge example <?php $array1 = []; $array2 = [1 => "data"]; $result = array_merge($array1, $array2); print_r($result); Don't forget that numeric keys will be renumbered! Array ( [0] => data ) If you want to append array elements from the second array to the first array while not overwriting the elements from the first array and not re-indexing, use the + array union operator: <?php $array1 = [0 => 'zero_a', 2 => 'two_a', 3 => 'three_a']; $array2 = [1 => 'one_b', 3 => 'three_b', 4 => 'four_b']; $result = $array1 + $array2; var_dump($result); The keys from the first array will be preserved. If an array key exists in both arrays, then the element from the first array will be used and the matching key's element from the second array will be ignored. array(5) { [0]=> string(6) "zero_a" [2]=> string(5) "two_a" [3]=> string(7) "three_a" [1]=> string(5) "one_b" [4]=> string(6) "four_b" }

array_merge_recursive array_replace array_combine array operators
