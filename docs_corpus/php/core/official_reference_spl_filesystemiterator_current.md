## FilesystemIterator::current

The current file

```php
public stringSplFileInfoFilesystemIteratorFilesystemIterator::current
```

Get file information of the current element.

The filename, file information, or $this depending on the set flags. See the FilesystemIterator constants.

FilesystemIterator::current example This example will list the contents of the directory containing the script. <?php $iterator = new FilesystemIterator(__DIR__, FilesystemIterator::CURRENT_AS_PATHNAME); foreach ($iterator as $fileinfo) { echo $iterator->current() . "\n"; } ?> /www/examples/. /www/examples/.. /www/examples/apple.jpg /www/examples/banana.jpg /www/examples/example.php

FilesystemIterator constants DirectoryIterator::current DirectoryIterator::getFileName
