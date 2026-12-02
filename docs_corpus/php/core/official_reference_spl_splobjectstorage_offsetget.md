## SplObjectStorage::offsetGet

Returns the data associated with an object

```php
public mixedSplObjectStorage::offsetGet objectobject
```

Returns the data associated with an object in the storage.

object The object to look for.

The data previously associated with the object in the storage.

Throws UnexpectedValueException when object could not be found.

SplObjectStorage::offsetGet example <?php $s = new SplObjectStorage; $o1 = new stdClass; $o2 = new stdClass; $s[$o1] = "hello"; $s->offsetSet($o2); var_dump($s->offsetGet($o1)); // Similar to $s[$o1] var_dump($s->offsetGet($o2)); // Similar to $s[$o2] ?> string(5) "hello" NULL

SplObjectStorage::offsetSet SplObjectStorage::offsetExists SplObjectStorage::offsetUnset
