## DirectoryIterator::next

Move forward to next DirectoryIterator item

```php
public voidDirectoryIterator::next
```

Move forward to the next DirectoryIterator item.

DirectoryIterator::next example List the contents of a directory using a while loop. <?php $iterator = new DirectoryIterator(dirname(__FILE__)); while($iterator->valid()) { echo $iterator->getFilename() . "\n"; $iterator->next(); } ?> . .. apple.jpg banana.jpg index.php pear.jpg

DirectoryIterator::current DirectoryIterator::key DirectoryIterator::rewind DirectoryIterator::valid Iterator::next
