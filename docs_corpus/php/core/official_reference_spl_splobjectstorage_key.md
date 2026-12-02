## SplObjectStorage::key

Returns the index at which the iterator currently is

```php
public intSplObjectStorage::key
```

Returns the index at which the iterator currently is.

The index corresponding to the position of the iterator.

SplObjectStorage::key example <?php $s = new SplObjectStorage(); $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1, "d1"); $s->offsetSet($o2, "d2"); $s->rewind(); while($s->valid()) { $index = $s->key(); $object = $s->current(); // similar to current($s) var_dump($index); var_dump($object); $s->next(); } ?> int(0) object(stdClass)#2 (0) { } int(1) object(stdClass)#3 (0) { }

SplObjectStorage::rewind SplObjectStorage::current SplObjectStorage::next SplObjectStorage::valid
