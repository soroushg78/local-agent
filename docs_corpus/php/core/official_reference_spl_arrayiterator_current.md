## ArrayIterator::current

Return current array entry

```php
public mixedArrayIterator::current
```

Get the current array entry.

The current array entry.

ArrayIterator::current example <?php $array = array('1' => 'one', '2' => 'two', '3' => 'three'); $arrayobject = new ArrayObject($array); for($iterator = $arrayobject->getIterator(); $iterator->valid(); $iterator->next()) { echo $iterator->key() . ' => ' . $iterator->current() . "\n"; } ?> 1 => one 2 => two 3 => three
