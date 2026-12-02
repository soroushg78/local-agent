## DirectoryIterator::getFilename

Return file name of current DirectoryIterator item

```php
public stringDirectoryIterator::getFilename
```

Get the file name of the current DirectoryIterator item.

Returns the file name of the current DirectoryIterator item.

A DirectoryIterator::getFilename example This example will list the contents of the directory containing the script. <?php $dir = new DirectoryIterator(dirname(__FILE__)); foreach ($dir as $fileinfo) { echo $fileinfo->getFilename() . "\n"; } ?> . .. apple.jpg banana.jpg index.php pear.jpg

DirectoryIterator::getBasename DirectoryIterator::getPath DirectoryIterator::getPathname pathinfo
