## SplObjectStorage::serialize

Serializes the storage

```php
public stringSplObjectStorage::serialize
```

Returns a string representation of the storage.

A string representing the storage.

SplObjectStorage::serialize example <?php $s = new SplObjectStorage; $o = new stdClass; $s[$o] = "data"; echo $s->serialize()."\n"; ?> x:i:1;O:8:"stdClass":0:{},s:4:"data";;m:a:0:{}

SplObjectStorage::unserialize
