## SplObjectStorage::removeAll

Removes objects contained in another storage from the current storage

```php
public intSplObjectStorage::removeAll SplObjectStoragestorage
```

Removes objects contained in another storage from the current storage.

storage The storage containing the elements to remove.

Returns the number of remaining objects.

SplObjectStorage::removeAll example <?php $o1 = new stdClass; $o2 = new stdClass; $a = new SplObjectStorage(); $a[$o1] = "foo"; $b = new SplObjectStorage(); $b[$o1] = "bar"; $b[$o2] = "gee"; var_dump(count($b)); $b->removeAll($a); var_dump(count($b)); ?> int(2) int(1)

SplObjectStorage::addAll
