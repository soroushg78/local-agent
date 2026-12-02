## SplFileInfo::getOwner

Gets the owner of the file

```php
public intfalseSplFileInfo::getOwner
```

Gets the file owner. The owner ID is returned in numerical format.

The owner id in numerical format on success, or `false` on failure.

Throws RuntimeException on error.

SplFileInfo::getOwner example <?php $info = new SplFileInfo('example.jpg'); echo $info->getFilename() . ' belongs to owner id ' . $info->getOwner() . "\n"; print_r(posix_getpwuid($info->getOwner())); ?> example.jpg belongs to user id 501 Array ( [name] => tom [passwd] => x [uid] => 501 [gid] => 42 [gecos] => Tom Cat [dir] => /home/tom [shell] => /bin/bash )

posix_getpwuid SplFileInfo::getGroup
