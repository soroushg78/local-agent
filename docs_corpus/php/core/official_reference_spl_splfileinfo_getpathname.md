## SplFileInfo::getPathname

Gets the path to the file

```php
public stringSplFileInfo::getPathname
```

Returns the path to the file.

The path to the file.

SplFileInfo::getPathname example <?php $info = new SplFileInfo('/usr/bin/php'); var_dump($info->getPathname()); ?> string(12) "/usr/bin/php"

SplFileInfo::getRealPath
