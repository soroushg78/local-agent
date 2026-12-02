## GlobIterator::count

Get the number of directories and files

```php
public intGlobIterator::count
```

Gets the number of directories and files found by the glob expression.

The number of returned directories and files, as an int.

GlobIterator::count example <?php $iterator = new GlobIterator('*.xml'); printf("Matched %d item(s)\r\n", $iterator->count()); ?> Matched 8 item(s)

GlobIterator::__construct count glob
