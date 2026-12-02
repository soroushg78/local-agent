## array_count_values

Counts the occurrences of each distinct value in an array

```php
arrayarray_count_values arrayarray
```

array_count_values returns an array using the values of array (which must be s or `string`s) as keys and their frequency in array as values.

array The array of values to count

Returns an associative array of values from array as keys and their count as value.

Throws E_WARNING for every element which is not string or int.

array_count_values example <?php $array = array(1, "hello", 1, "world", "hello"); print_r(array_count_values($array)); ?> Array ( [1] => 2 [hello] => 2 [world] => 1 )

count array_unique array_values count_chars
