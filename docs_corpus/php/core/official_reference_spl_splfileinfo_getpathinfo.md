## SplFileInfo::getPathInfo

Gets an SplFileInfo object for the path

```php
public SplFileInfonullSplFileInfo::getPathInfo stringnullclass`null`
```

Gets an SplFileInfo object for the parent of the current file.

class Name of an SplFileInfo derived class to use, or itself if `null`.

Returns an SplFileInfo object for the parent path of the file on success, or `null` on failure.

8.0.0 class is now nullable.

SplFileInfo::getPathInfo example <?php $info = new SplFileInfo('/usr/bin/php'); $parent_info = $info->getPathInfo(); var_dump($parent_info->getRealPath()); ?> string(8) "/usr/bin"

SplFileInfo::setInfoClass
