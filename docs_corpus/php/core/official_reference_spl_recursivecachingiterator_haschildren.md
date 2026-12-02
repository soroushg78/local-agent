## RecursiveCachingIterator::hasChildren

Check whether the current element of the inner iterator has children

```php
public boolRecursiveCachingIterator::hasChildren
```

Checks whether the current element has children. The inner iterator is asked when the iterator moves to the element, so this method returns the result that was stored at that time.

Returns `true` if the current element has children, `false` otherwise.
