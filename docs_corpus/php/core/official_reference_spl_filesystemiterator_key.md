## FilesystemIterator::key

Retrieve the key for the current file

```php
public stringFilesystemIterator::key
```

Returns the pathname or filename depending on the set flags. See the FilesystemIterator constants.

FilesystemIterator::key example This example will list the contents of the directory containing the script. <?php $iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_FILENAME); foreach ($iterator as $fileinfo) { echo $iterator->key() . "\n"; } ?> . .. apple.jpg banana.jpg example.php

FilesystemIterator constants DirectoryIterator::key DirectoryIterator::getFilename DirectoryIterator::getPathname
