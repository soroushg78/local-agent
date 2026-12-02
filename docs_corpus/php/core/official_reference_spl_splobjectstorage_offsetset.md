## SplObjectStorage::offsetSet

Associates data to an object in the storage

```php
public voidSplObjectStorage::offsetSet objectobject mixedinfo`null`
```

Associate data to an object in the storage.

SplObjectStorage::offsetSet is an alias of SplObjectStorage::attach.

object The object to associate data with. info The data to associate with the object.

SplObjectStorage::offsetSet example <?php $s = new SplObjectStorage; $o1 = new stdClass; $s->offsetSet($o1, "hello"); // Similar to $s[$o1] = "hello"; var_dump($s[$o1]); ?> string(5) "hello"

SplObjectStorage::attach SplObjectStorage::offsetGet SplObjectStorage::offsetExists SplObjectStorage::offsetUnset
