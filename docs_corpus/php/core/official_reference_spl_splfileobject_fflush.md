## SplFileObject::fflush

Flushes the output to the file

```php
public boolSplFileObject::fflush
```

Forces a write of all buffered output to the file.

Returns `true` on success or `false` on failure.

SplFileObject::fflush example <?php $file = new SplFileObject('misc.txt', 'r+'); $file->rewind(); $file->fwrite("Foo"); $file->fflush(); $file->ftruncate($file->ftell()); ?>

SplFileObject::fwrite
