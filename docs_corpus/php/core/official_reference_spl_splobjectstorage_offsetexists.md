## SplObjectStorage::offsetExists

Checks whether an object exists in the storage

```php
public boolSplObjectStorage::offsetExists objectobject
```

Checks whether an object exists in the storage.

SplObjectStorage::offsetExists is an alias of SplObjectStorage::contains.

object The object to look for.

Returns `true` if the object exists in the storage, and `false` otherwise.

SplObjectStorage::offsetExists example <?php $s = new SplObjectStorage; $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1); var_dump($s->offsetExists($o1)); // Similar to isset($s[$o1]) var_dump($s->offsetExists($o2)); // Similar to isset($s[$o2]) ?> bool(true) bool(false)

SplObjectStorage::offsetSet SplObjectStorage::offsetGet SplObjectStorage::offsetUnset
