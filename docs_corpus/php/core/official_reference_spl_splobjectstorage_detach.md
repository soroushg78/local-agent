## SplObjectStorage::detach

Removes an object from the storage

```php
#[\Deprecated(since: '8.5', message: "use method SplObjectStorage::offsetUnset() instead")] public voidSplObjectStorage::detach objectobject
```

Removes the object from the storage.

object The object to remove.

SplObjectStorage::detach example <?php $o = new stdClass; $s = new SplObjectStorage(); $s->attach($o); var_dump(count($s)); $s->detach($o); var_dump(count($s)); ?> int(1) int(0)

SplObjectStorage::attach SplObjectStorage::removeAll
