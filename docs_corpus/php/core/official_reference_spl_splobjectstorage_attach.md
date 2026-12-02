## SplObjectStorage::attach

Adds an object in the storage

```php
#[\Deprecated(since: '8.5', message: "use method SplObjectStorage::offsetSet() instead")] public voidSplObjectStorage::attach objectobject mixedinfo`null`
```

Adds an object inside the storage, and optionally associate it to some data.

This method is an alias of SplObjectStorage::offsetSet.

object The object to add. info The data to associate with the object.

SplObjectStorage::attach example <?php $o1 = new stdClass; $o2 = new stdClass; $s = new SplObjectStorage(); $s->attach($o1); // similar to $s[$o1] = NULL; $s->attach($o2, "hello"); // similar to $s[$o2] = "hello"; var_dump($s[$o1]); var_dump($s[$o2]); ?> NULL string(5) "hello"

SplObjectStorage::detach SplObjectStorage::offsetSet
