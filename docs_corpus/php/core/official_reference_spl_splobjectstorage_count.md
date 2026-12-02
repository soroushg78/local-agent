## SplObjectStorage::count

Returns the number of objects in the storage

```php
public intSplObjectStorage::count intmodeCOUNT_NORMAL
```

Counts the number of objects in the storage.

mode If the optional mode parameter is set to COUNT_RECURSIVE (or 1), SplObjectStorage::count will recursively count the storage.

The number of objects in the storage.

SplObjectStorage::count example <?php $s = new SplObjectStorage(); $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1); $s->offsetSet($o2); $s->offsetSet($o1); var_dump($s->count()); var_dump(count($s)); ?> int(2) int(2)

SplObjectStorage::attach SplObjectStorage::detach
