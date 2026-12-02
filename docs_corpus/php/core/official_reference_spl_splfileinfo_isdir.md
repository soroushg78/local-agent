## SplFileInfo::isDir

Tells if the file is a directory

```php
public boolSplFileInfo::isDir
```

This method can be used to determine if the file is a directory.

Returns `true` if a directory, `false` otherwise.

SplFileInfo::isDir example <?php $d = new SplFileInfo(dirname(__FILE__)); var_dump($d->isDir()); $d = new SplFileInfo(__FILE__); var_dump($d->isDir()); ?> bool(true) bool(false)
