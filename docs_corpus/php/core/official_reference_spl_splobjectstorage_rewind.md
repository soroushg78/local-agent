## SplObjectStorage::rewind

Rewind the iterator to the first storage element

```php
public voidSplObjectStorage::rewind
```

Rewind the iterator to the first storage element.

SplObjectStorage::rewind example <?php $s = new SplObjectStorage(); $o1 = new stdClass; $o2 = new stdClass; $s->offsetSet($o1, "d1"); $s->offsetSet($o2, "d2"); $s->rewind(); while($s->valid()) { $index = $s->key(); $object = $s->current(); // similar to current($s) $data = $s->getInfo(); var_dump($object); var_dump($data); $s->next(); } ?> object(stdClass)#2 (0) { } string(2) "d1" object(stdClass)#3 (0) { } string(2) "d2"

SplObjectStorage::next
