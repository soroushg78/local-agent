## DirectoryIterator::__toString

Get file name as a string

```php
public stringDirectoryIterator::__toString
```

Get the file name of the current DirectoryIterator item.

Returns the file name of the current DirectoryIterator item.

A DirectoryIterator::__toString example This example will list the contents of the directory containing the script. <?php $dir = new DirectoryIterator(dirname(__FILE__)); foreach ($dir as $fileinfo) { echo $fileinfo; } ?> . .. apple.jpg banana.jpg index.php pear.jpg

DirectoryIterator::getFilename The __toString() magic method
