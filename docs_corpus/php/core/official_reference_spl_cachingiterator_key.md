## CachingIterator::key

Return the key for the current element

```php
public mixedCachingIterator::key
```

Returns the key of the current element.

As the CachingIterator is one element ahead of its inner iterator, this is the key that was stored when the iterator last moved, not the current key of the inner iterator.

Returns the key of the current element, or `null` if the iterator is not valid.
