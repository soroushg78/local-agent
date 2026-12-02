## SplFileInfo::getRealPath

Gets absolute path to file

```php
public stringfalseSplFileInfo::getRealPath
```

This method expands all symbolic links, resolves relative references and returns the real path to the file.

Returns the path to the file, or `false` if the file does not exist.

SplFileInfo::getRealPath example <?php $info = new SplFileInfo('/..//./../../'.__FILE__); var_dump($info->getRealPath()); $info = new SplFileInfo('/tmp'); var_dump($info->getRealPath()); $info = new SplFileInfo('/I/Do/Not/Exist'); var_dump($info->getRealPath()); $info = new SplFileInfo('php://output'); var_dump($info->getRealPath()); $info = new SplFileInfo(""); var_dump($info->getRealPath()); ?> string(28) "/private/tmp/phptempfile.php" string(12) "/private/tmp" bool(false) bool(false) string(12) "/private/tmp"

SplFileInfo::isLink realpath
