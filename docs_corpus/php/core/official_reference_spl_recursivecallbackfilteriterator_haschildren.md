## RecursiveCallbackFilterIterator::hasChildren

Check whether the inner iterator's current element has children

```php
public boolRecursiveCallbackFilterIterator::hasChildren
```

Returns `true` if the current element has children, `false` otherwise.

Returns `true` if the current element has children, `false` otherwise.

RecursiveCallbackFilterIterator::hasChildren basic usage <?php $dir = new RecursiveDirectoryIterator(__DIR__); // Recursively iterate over XML files $files = new RecursiveCallbackFilterIterator($dir, function ($current, $key, $iterator) { // Allow recursion into directories if ($iterator->hasChildren()) { return TRUE; } // Check for XML file if (!strcasecmp($current->getExtension(), 'xml')) { return TRUE; } return FALSE; }); ?>

RecursiveCallbackFilterIterator Examples RecursiveCallbackFilterIterator::__construct RecursiveCallbackFilterIterator::getChildren
