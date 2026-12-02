## DirectoryIterator::key

Return the key for the current DirectoryIterator item

```php
public mixedDirectoryIterator::key
```

Get the key for the current DirectoryIterator item.

The key for the current DirectoryIterator item as an .

8.1.0 When the iterator is uninitialized, an Error is thrown now. Previously, the method returned `false`.

A DirectoryIterator::key example <?php $dir = new DirectoryIterator(dirname(__FILE__)); foreach ($dir as $fileinfo) { if (!$fileinfo->isDot()) { echo $fileinfo->key() . " => " . $fileinfo->getFilename() . "\n"; } } ?> 0 => apple.jpg 1 => banana.jpg 2 => index.php 3 => pear.jpg

DirectoryIterator::current DirectoryIterator::next DirectoryIterator::rewind DirectoryIterator::valid Iterator::key
