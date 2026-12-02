## SplFileInfo::isFile

Tells if the object references a regular file

```php
public boolSplFileInfo::isFile
```

Checks if the file referenced by this SplFileInfo object exists and is a regular file.

Returns `true` if the file exists and is a regular file (not a link), `false` otherwise.

SplFileInfo::isFile example <?php $info = new SplFileInfo(__FILE__); var_dump($info->isFile()); $info = new SplFileInfo(dirname(__FILE__)); var_dump($info->isFile()); ?> bool(true) bool(false)
