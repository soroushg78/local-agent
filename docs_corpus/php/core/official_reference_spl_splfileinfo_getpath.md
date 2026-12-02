## SplFileInfo::getPath

Gets the path without filename

```php
public stringSplFileInfo::getPath
```

Returns the path to the file, omitting the filename and any trailing slash.

Returns the path to the file.

SplFileInfo::getPath example <?php $info = new SplFileInfo('/usr/bin/php'); var_dump($info->getPath()); $info = new SplFileInfo('/usr/'); var_dump($info->getPath());?> string(8) "/usr/bin" string(4) "/usr"

SplFileInfo::getRealPath SplFileInfo::getFilename SplFileInfo::getPathInfo
