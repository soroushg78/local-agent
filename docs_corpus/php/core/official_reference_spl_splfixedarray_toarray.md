## SplFixedArray::toArray

Returns a PHP array from the fixed array

```php
public arraySplFixedArray::toArray
```

Returns a PHP array from the fixed array.

Returns a PHP array, similar to the fixed array.

SplFixedArray::toArray example <?php $fa = new SplFixedArray(3); $fa[0] = 0; $fa[2] = 2; var_dump($fa->toArray()); ?> array(3) { [0]=> int(0) [1]=> NULL [2]=> int(2) }
