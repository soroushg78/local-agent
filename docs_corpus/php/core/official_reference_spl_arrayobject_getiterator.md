## ArrayObject::getIterator

Create a new iterator from an ArrayObject instance

```php
public IteratorArrayObject::getIterator
```

Create a new Iterator (default is ArrayIterator) from an ArrayObject instance.

An iterator from an ArrayObject.

ArrayObject::getIterator example <?php $array = [ '1' => 'one', '2' => 'two', '3' => 'three', ]; $arrayobject = new ArrayObject($array); $iterator = $arrayobject->getIterator(); while ($iterator->valid()) { echo $iterator->key() . ' => ' . $iterator->current() . "\n"; $iterator->next(); } ?> 1 => one 2 => two 3 => three
