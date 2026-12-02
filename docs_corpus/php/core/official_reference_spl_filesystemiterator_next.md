## FilesystemIterator::next

Move to the next file

```php
public voidFilesystemIterator::next
```

Move to the next file.

FilesystemIterator::next example List the contents of a directory using a while loop. <?php $iterator = new FilesystemIterator(dirname(__FILE__)); while($iterator->valid()) { echo $iterator->getFilename() . "\n"; $iterator->next(); } ?> apple.jpg banana.jpg example.php

DirectoryIterator::next
