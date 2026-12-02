## DirectoryIterator::current

Return the current DirectoryIterator item

```php
public mixedDirectoryIterator::current
```

Get the current DirectoryIterator item.

The current DirectoryIterator item.

A DirectoryIterator::current example This example will list the contents of the directory containing the script. <?php $iterator = new DirectoryIterator(__DIR__); while($iterator->valid()) { $file = $iterator->current(); echo $iterator->key() . " => " . $file->getFilename() . "\n"; $iterator->next(); } ?> 0 => . 1 => .. 2 => apple.jpg 3 => banana.jpg 4 => index.php 5 => pear.jpg

DirectoryIterator::key DirectoryIterator::next DirectoryIterator::rewind DirectoryIterator::valid Iterator::current
