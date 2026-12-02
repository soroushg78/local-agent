## SplObjectStorage::contains

Checks if the storage contains a specific object

```php
#[\Deprecated(since: '8.5', message: "use method SplObjectStorage::offsetExists() instead")] public boolSplObjectStorage::contains objectobject
```

Checks if the storage contains the object provided.

object The object to look for.

Returns `true` if the object is in the storage, `false` otherwise.

SplObjectStorage::contains example <?php $o1 = new stdClass; $o2 = new stdClass; $s = new SplObjectStorage(); $s[$o1] = "hello"; var_dump($s->contains($o1)); var_dump($s->contains($o2)); ?> bool(true) bool(false)

SplObjectStorage::offsetExists
