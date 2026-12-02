## spl_classes

Return available SPL classes

```php
#[\Deprecated(since: '8.6', message: "use ReflectionExtension::getClassNames() instead")] arrayspl_classes
```

This function returns an array with the current available SPL classes.

Returns an array containing the currently available SPL classes.

spl_classes example <?php print_r(spl_classes()); ?> Array ( [ArrayObject] => ArrayObject [ArrayIterator] => ArrayIterator [CachingIterator] => CachingIterator [RecursiveCachingIterator] => RecursiveCachingIterator [DirectoryIterator] => DirectoryIterator [FilterIterator] => FilterIterator [LimitIterator] => LimitIterator [ParentIterator] => ParentIterator [RecursiveDirectoryIterator] => RecursiveDirectoryIterator [RecursiveIterator] => RecursiveIterator [RecursiveIteratorIterator] => RecursiveIteratorIterator [SeekableIterator] => SeekableIterator [SimpleXMLIterator] => SimpleXMLIterator )
