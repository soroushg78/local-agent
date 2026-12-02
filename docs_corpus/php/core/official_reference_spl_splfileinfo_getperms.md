## SplFileInfo::getPerms

Gets file permissions

```php
public intfalseSplFileInfo::getPerms
```

Gets the file permissions for the file.

Returns the file permissions on success, or `false` on failure.

SplFileInfo::getPerms example <?php $info = new SplFileInfo('/tmp'); echo substr(sprintf('%o', $info->getPerms()), -4); $info = new SplFileInfo(__FILE__); echo substr(sprintf('%o', $info->getPerms()), -4); ?> 1777 0644
