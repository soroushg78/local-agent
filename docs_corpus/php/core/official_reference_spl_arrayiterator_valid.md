## ArrayIterator::valid

Check whether array contains more entries

```php
public boolArrayIterator::valid
```

Checks if the array contains any more entries.

Returns `true` if the iterator is valid, otherwise `false`

ArrayIterator::valid example <?php $array = array('1' => 'one'); $arrayobject = new ArrayObject($array); $iterator = $arrayobject->getIterator(); var_dump($iterator->valid()); //bool(true) $iterator->next(); // advance to the next item //bool(false) because there is only one array element var_dump($iterator->valid()); ?>
