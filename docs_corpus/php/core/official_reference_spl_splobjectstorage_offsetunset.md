## SplObjectStorage::offsetUnset

Removes an object from the storage

```php
public voidSplObjectStorage::offsetUnset objectobject
```

Removes an object from the storage.

SplObjectStorage::offsetUnset is an alias of SplObjectStorage::detach.

object The object to remove.

SplObjectStorage::offsetUnset example <?php $o = new stdClass; $s = new SplObjectStorage(); $s->offsetSet($o); var_dump(count($s)); $s->offsetUnset($o); // Similar to unset($s[$o]) var_dump(count($s)); ?> int(1) int(0)

SplObjectStorage::offsetGet SplObjectStorage::offsetSet SplObjectStorage::offsetExists
