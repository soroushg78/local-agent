## DirectoryIterator::isDot

Determine if current DirectoryIterator item is '.' or '..'

```php
public boolDirectoryIterator::isDot
```

Determines if the current DirectoryIterator item is a directory and either . or ..

`true` if the entry is . or .., otherwise `false`

A DirectoryIterator::isDot example This example will list all files, omitting the . and .. entries. <?php $iterator = new DirectoryIterator(dirname(__FILE__)); foreach ($iterator as $fileinfo) { if (!$fileinfo->isDot()) { echo $fileinfo->getFilename() . "\n"; } } ?> apple.jpg banana.jpg example.php pears.jpg

DirectoryIterator::getType DirectoryIterator::isDir DirectoryIterator::isFile DirectoryIterator::isLink
