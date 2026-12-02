## array_shift

Shift an element off the beginning of array

```php
mixedarray_shift arrayarray
```

array_shift shifts the first value of the array off and returns it, shortening the array by one element and moving everything down. All numerical array keys will be modified to start counting from zero while literal keys won't be affected.

array The input array.

Returns the shifted value, or `null` if array is empty or is not an array.

array_shift example <?php $stack = array("orange", "banana", "apple", "raspberry"); $fruit = array_shift($stack); print_r($stack); ?> Array ( [0] => banana [1] => apple [2] => raspberry ) and orange will be assigned to $fruit.

array_unshift array_push array_pop
