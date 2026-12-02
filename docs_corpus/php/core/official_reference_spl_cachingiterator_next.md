## CachingIterator::next

Move the iterator forward

```php
public voidCachingIterator::next
```

Moves the iterator forward.

If the inner iterator is valid, its current key and element become the current key and element of the CachingIterator, and are added to the cache if CachingIterator::FULL_CACHE is set. The inner iterator is then moved forward. Otherwise, the CachingIterator is no longer valid.
