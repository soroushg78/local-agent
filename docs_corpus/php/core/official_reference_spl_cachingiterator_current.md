## CachingIterator::current

Return the current element

```php
public mixedCachingIterator::current
```

Returns the current element.

As the CachingIterator is one element ahead of its inner iterator, this is the element that was stored when the iterator last moved, not the current element of the inner iterator.

Returns the current element, or `null` if the iterator is not valid.
