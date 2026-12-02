## array_pop

Pop the element off the end of array

```php
mixedarray_pop arrayarray
```

array_pop pops and returns the value of the last element of array, shortening the array by one element.

array The array to get the value from.

Returns the value of the last element of array. If array is empty, `null` will be returned.

array_pop example <?php $stack = array("orange", "banana", "apple", "raspberry"); $fruit = array_pop($stack); print_r($stack); ?> After this, $stack will have only 3 elements: Array ( [0] => orange [1] => banana [2] => apple ) and raspberry will be assigned to $fruit.

array_push array_shift array_unshift
