## CachingIterator::offsetExists

Check whether an element exists in the cache

```php
public boolCachingIterator::offsetExists stringkey
```

Checks whether an element is stored under key in the cache. This method is called when isset or empty is used on the CachingIterator with array syntax, such as isset($iterator['key']).

The CachingIterator::FULL_CACHE flag must be set.

- **key**: The key being checked.

Returns `true` if an element is stored under key in the cache, `false` otherwise.

Throws a BadMethodCallException if the CachingIterator::FULL_CACHE flag is not set.
