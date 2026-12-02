## CachingIterator::offsetSet

Set an element in the cache

```php
public voidCachingIterator::offsetSet stringkey mixedvalue
```

Stores value under key in the cache. This method is called when a value is assigned to the CachingIterator with array syntax, such as $iterator['key'] = $value. The inner iterator is not modified.

The CachingIterator::FULL_CACHE flag must be set.

- **key**: The key of the element to be set.

- **value**: The new value for the key.

Throws a BadMethodCallException if the CachingIterator::FULL_CACHE flag is not set.
