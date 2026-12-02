## SplFixedArray::count

Returns the size of the array

```php
public intSplFixedArray::count
```

Returns the size of the array.

Returns the size of the array.

SplFixedArray::count example <?php $array = new SplFixedArray(5); echo $array->count() . "\n"; echo count($array) . "\n"; ?> 5 5

This method is functionally equivalent to SplFixedArray::getSize.

The count of elements is always equal to the set size because all values are initially initialized with `null`.
