## SplFileInfo::getMTime

Gets the last modified time

```php
public intfalseSplFileInfo::getMTime
```

Returns the time when the contents of the file were changed. The time returned is a Unix timestamp.

Returns the last modified time for the file, in a Unix timestamp on success, or `false` on failure.

SplFileInfo::getMTime example <?php $info = new SplFileInfo('example.jpg'); echo 'Last modified at ' . date('g:i a', $info->getMTime()); ?> Last modified at 1:49 pm

filemtime SplFileInfo::getATime SplFileInfo::getCTime
