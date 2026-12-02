## SplFileInfo::isReadable

Tells if file is readable

```php
public boolSplFileInfo::isReadable
```

Check if the file is readable.

Returns `true` if readable, `false` otherwise.

SplFileInfo::isReadable example <?php $info = new SplFileInfo('readable.jpg'); if ($info->isReadable()) { echo $info->getFilename() . ' is readable'; } ?> readable.jpg is readable
