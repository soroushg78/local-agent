## SplFileInfo::isLink

Tells if the file is a link

```php
public boolSplFileInfo::isLink
```

Use this method to check if the file referenced by the SplFileInfo object is a link.

Returns `true` if the file is a link, `false` otherwise.

SplFileInfo::isLink example <?php $info = new SplFileInfo('/path/to/symlink'); if ($info->isLink()) { echo 'The real path is '.$info->getRealPath(); } ?>

SplFileInfo::getRealPath
