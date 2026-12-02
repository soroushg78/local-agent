## ArrayIterator::next

Move to next entry

```php
public voidArrayIterator::next
```

Moves the iterator to the next entry.

ArrayIterator::next example <?php $arrayobject = new ArrayObject(); $arrayobject[] = 'zero'; $arrayobject[] = 'one'; $iterator = $arrayobject->getIterator(); while($iterator->valid()) { echo $iterator->key() . ' => ' . $iterator->current() . "\n"; $iterator->next(); } ?> 0 => zero 1 => one
