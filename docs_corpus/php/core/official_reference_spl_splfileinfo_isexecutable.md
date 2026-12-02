## SplFileInfo::isExecutable

Tells if the file is executable

```php
public boolSplFileInfo::isExecutable
```

Checks if the file is executable.

Returns `true` if executable, `false` otherwise.

SplFileInfo::isExecutable example <?php $info = new SplFileInfo('/usr/bin/php'); var_dump($info->isExecutable()); $info = new SplFileInfo('/usr/bin'); var_dump($info->isExecutable()); $info = new SplFileInfo('foo'); var_dump($info->isExecutable()); ?> bool(true) bool(true) bool(false)
