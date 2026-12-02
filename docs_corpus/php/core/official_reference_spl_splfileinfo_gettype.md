## SplFileInfo::getType

Gets file type

```php
public stringfalseSplFileInfo::getType
```

Returns the type of the file referenced.

A string representing the type of the entry. May be one of file, link, dir, block, fifo, char, socket, or unknown, or `false` on failure.

Throws a RuntimeException on error.

SplFileInfo::getType example <?php $info = new SplFileInfo(__FILE__); echo $info->getType().PHP_EOL; $info = new SplFileInfo(dirname(__FILE__)); echo $info->getType(); ?> file dir
