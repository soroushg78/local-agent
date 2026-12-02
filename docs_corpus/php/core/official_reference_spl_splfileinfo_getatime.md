## SplFileInfo::getATime

Gets last access time of the file

```php
public intfalseSplFileInfo::getATime
```

Gets the last access time for the file.

Returns the time the file was last accessed on success, or `false` on failure.

Throws RuntimeException on error.

SplFileInfo::getATime example <?php $info = new SplFileInfo('example.jpg'); echo 'Last accessed at ' . date('g:i a', $info->getATime()); ?> Last accessed at 1:49 pm

fileatime SplFileInfo::getCTime SplFileInfo::getMTime
