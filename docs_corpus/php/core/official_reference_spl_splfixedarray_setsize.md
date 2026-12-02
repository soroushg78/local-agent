## SplFixedArray::setSize

Change the size of an array

```php
public trueSplFixedArray::setSize intsize
```

Change the size of an array to the new size of size. If size is less than the current array size, any values after the new size will be discarded. If size is greater than the current array size, the array will be padded with `null` values.

size The new array size. This should be a value between 0 and PHP_INT_MAX.

Throws ValueError when size is less than zero.

SplFixedArray::setSize example <?php $array = new SplFixedArray(5); echo $array->getSize()."\n"; $array->setSize(10); echo $array->getSize()."\n"; ?> 5 10
