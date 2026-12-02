## SplFileInfo::getCTime

Gets the inode change time

```php
public intfalseSplFileInfo::getCTime
```

Returns the inode change time for the file. The time returned is a Unix timestamp.

The last change time, in a Unix timestamp on success, or `false` on failure.

Throws RuntimeException on error.

SplFileInfo::getCTime example <?php $info = new SplFileInfo('example.jpg'); echo 'Last changed at ' . date('g:i a', $info->getCTime()); ?> Last changed at 1:49 pm

filectime SplFileInfo::getATime SplFileInfo::getMTime
