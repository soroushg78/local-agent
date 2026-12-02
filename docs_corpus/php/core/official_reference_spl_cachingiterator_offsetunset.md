## CachingIterator::offsetUnset

Remove an element from the cache

```php
public voidCachingIterator::offsetUnset stringkey
```

Removes the element stored under key from the cache. This method is called when unset is used on the CachingIterator with array syntax, such as unset($iterator['key']). The inner iterator is not modified.

The CachingIterator::FULL_CACHE flag must be set.

- **key**: The key of the element to be removed.

Throws a BadMethodCallException if the CachingIterator::FULL_CACHE flag is not set.
