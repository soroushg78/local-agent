## ArrayIterator::rewind

Rewind array back to the start

```php
public voidArrayIterator::rewind
```

This rewinds the iterator to the beginning.

ArrayIterator::rewind example <?php $arrayobject = new ArrayObject(); $arrayobject[] = 'zero'; $arrayobject[] = 'one'; $arrayobject[] = 'two'; $iterator = $arrayobject->getIterator(); $iterator->next(); echo $iterator->key(); //1 $iterator->rewind(); //rewinding to the beginning echo $iterator->key(); //0 ?>
