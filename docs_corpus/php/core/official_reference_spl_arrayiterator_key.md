## ArrayIterator::key

Return current array key

```php
public stringintnullArrayIterator::key
```

This function returns the current array key

The current array key.

ArrayIterator::key example <?php $array = array('key' => 'value'); $arrayobject = new ArrayObject($array); $iterator = $arrayobject->getIterator(); echo $iterator->key(); //key ?>
