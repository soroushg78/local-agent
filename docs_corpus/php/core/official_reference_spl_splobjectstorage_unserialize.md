## SplObjectStorage::unserialize

Unserializes a storage from its string representation

```php
public voidSplObjectStorage::unserialize stringdata
```

Unserializes storage entries and attach them to the current storage.

data The serialized representation of a storage.

SplObjectStorage::unserialize example <?php $s1 = new SplObjectStorage; $s2 = new SplObjectStorage; $o = new stdClass; $s1[$o] = "data"; $s2->unserialize($s1->serialize()); var_dump(count($s2)); ?> int(1)

SplObjectStorage::serialize
