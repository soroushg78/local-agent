## SplObjectStorage::valid

Returns if the current iterator entry is valid

```php
public boolSplObjectStorage::valid
```

Returns if the current iterator entry is valid.

Returns `true` if the iterator entry is valid, `false` otherwise.

SplObjectStorage::valid example <?php $s = new SplObjectStorage(); $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1, "d1"); $s->offsetSet($o2, "d2"); $s->rewind(); while($s->valid()) { echo $s->key()."\n"; $s->next(); } ?> 0 1

SplObjectStorage::current SplObjectStorage::getInfo
