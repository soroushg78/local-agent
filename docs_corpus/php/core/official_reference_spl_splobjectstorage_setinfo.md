## SplObjectStorage::setInfo

Sets the data associated with the current iterator entry

```php
public voidSplObjectStorage::setInfo mixedinfo
```

Associates data, or info, with the object currently pointed to by the iterator.

info The data to associate with the current iterator entry.

SplObjectStorage::setInfo example <?php $s = new SplObjectStorage(); $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1, "d1"); $s->offsetSet($o2, "d2"); $s->rewind(); while($s->valid()) { $s->setInfo("new"); $s->next(); } var_dump($s[$o1]); var_dump($s[$o2]); ?> string(3) "new" string(3) "new"

SplObjectStorage::current SplObjectStorage::rewind SplObjectStorage::key SplObjectStorage::next SplObjectStorage::valid SplObjectStorage::getInfo
