## FilesystemIterator::rewind

Rewinds back to the beginning

```php
public voidFilesystemIterator::rewind
```

Rewinds the directory back to the start.

FilesystemIterator::rewind example <?php $iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_FILENAME); echo $iterator->key() . "\n"; $iterator->next(); echo $iterator->key() . "\n"; $iterator->rewind(); echo $iterator->key() . "\n"; ?> apple.jpg banana.jpg apple.jpg

DirectoryIterator::rewind
