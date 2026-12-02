## SplObjectStorage::addAll

Adds all objects from another storage

```php
public intSplObjectStorage::addAll SplObjectStoragestorage
```

Adds all objects-data pairs from a different storage in the current storage.

storage The storage you want to import.

The number of objects in the storage.

SplObjectStorage::addAll example <?php $o = new stdClass; $a = new SplObjectStorage(); $a[$o] = "hello"; $b = new SplObjectStorage(); $b->addAll($a); echo $b[$o]."\n"; ?> hello

SplObjectStorage::removeAll
