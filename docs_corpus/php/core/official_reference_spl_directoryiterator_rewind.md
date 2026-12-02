## DirectoryIterator::rewind

Rewind the DirectoryIterator back to the start

```php
public voidDirectoryIterator::rewind
```

Rewind the DirectoryIterator back to the start.

DirectoryIterator::rewind example <?php $iterator = new DirectoryIterator(dirname(__FILE__)); $iterator->next(); echo $iterator->key(); //1 $iterator->rewind(); //rewinding to the beginning echo $iterator->key(); //0 ?>

DirectoryIterator::current DirectoryIterator::key DirectoryIterator::next DirectoryIterator::valid Iterator::rewind
