## FilesystemIterator::setFlags

Sets handling flags

```php
public voidFilesystemIterator::setFlags intflags
```

Sets handling flags.

flags The handling flags to set. See the FilesystemIterator constants.

FilesystemIterator::key example This example demonstrates the difference between the FilesystemIterator::KEY_AS_PATHNAME and FilesystemIterator::KEY_AS_FILENAME flags. <?php $iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_PATHNAME); echo "Key as Pathname:\n"; foreach ($iterator as $key => $fileinfo) { echo $key . "\n"; } $iterator->setFlags(FilesystemIterator::KEY_AS_FILENAME); echo "\nKey as Filename:\n"; foreach ($iterator as $key => $fileinfo) { echo $key . "\n"; } ?> Key as Pathname: /www/examples/. /www/examples/.. /www/examples/apple.jpg /www/examples/banana.jpg /www/examples/example.php Key as Filename: . .. apple.jpg banana.jpg example.php

FilesystemIterator::__construct FilesystemIterator::getFlags
