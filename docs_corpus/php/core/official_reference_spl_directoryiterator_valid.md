## DirectoryIterator::valid

Check whether current DirectoryIterator position is a valid file

```php
public boolDirectoryIterator::valid
```

Check whether current DirectoryIterator position is a valid file.

Returns `true` if the position is valid, otherwise `false`

A DirectoryIterator::valid example <?php $iterator = new DirectoryIterator(dirname(__FILE__)); // Loop to end of iterator while($iterator->valid()) { $iterator->next(); } $iterator->valid(); // FALSE $iterator->rewind(); $iterator->valid(); // TRUE ?>

DirectoryIterator::current DirectoryIterator::key DirectoryIterator::next DirectoryIterator::rewind Iterator::valid
