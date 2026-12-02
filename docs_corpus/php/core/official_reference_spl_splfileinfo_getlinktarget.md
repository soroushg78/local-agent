## SplFileInfo::getLinkTarget

Gets the target of a link

```php
public stringfalseSplFileInfo::getLinkTarget
```

Gets the target of a filesystem link.

The target may not be the real path on the filesystem. Use SplFileInfo::getRealPath to determine the true path on the filesystem.

Returns the target of the filesystem link on success, or `false` on failure.

Throws RuntimeException on error.

SplFileInfo::getLinkTarget example <?php $info = new SplFileInfo('/Users/bbieber/workspace'); if ($info->isLink()) { var_dump($info->getLinkTarget()); var_dump($info->getRealPath()); } ?> string(19) "Documents/workspace" string(34) "/Users/bbieber/Documents/workspace"

SplFileInfo::isLink SplFileInfo::getRealPath
