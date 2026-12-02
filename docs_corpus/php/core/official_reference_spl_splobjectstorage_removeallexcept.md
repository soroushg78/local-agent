## SplObjectStorage::removeAllExcept

Removes all objects except for those contained in another storage from the current storage

```php
public intSplObjectStorage::removeAllExcept SplObjectStoragestorage
```

Removes all objects except for those contained in another storage from the current storage.

storage The storage containing the elements to retain in the current storage.

Returns the number of remaining objects.

SplObjectStorage::removeAllExcept example <?php $a = (object) 'a'; $b = (object) 'b'; $c = (object) 'c'; $foo = new SplObjectStorage; $foo->offsetSet($a); $foo->offsetSet($b); $bar = new SplObjectStorage; $bar->offsetSet($b); $bar->offsetSet($c); $foo->removeAllExcept($bar); var_dump($foo->offsetExists($a)); var_dump($foo->offsetExists($b)); ?> bool(false) bool(true)
