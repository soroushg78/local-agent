## SplFixedArray::getSize

Gets the size of the array

```php
public intSplFixedArray::getSize
```

Gets the size of the array.

Returns the size of the array, as an int.

SplFixedArray::getSize example <?php $array = new SplFixedArray(5); echo $array->getSize()."\n"; $array->setSize(10); echo $array->getSize()."\n"; ?> 5 10

This method is functionally equivalent to SplFixedArray::count
