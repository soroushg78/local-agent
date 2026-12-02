## CachingIterator::setFlags

Set the flags for the CachingIterator object

```php
public voidCachingIterator::setFlags intflags
```

Replaces the flags of the CachingIterator with flags.

Turning CachingIterator::FULL_CACHE on empties the cache; elements are added to it from the next move of the iterator onwards.

- **flags**: A bitmask of the CachingIterator constants. At most one of CachingIterator::CALL_TOSTRING, CachingIterator::TOSTRING_USE_KEY, CachingIterator::TOSTRING_USE_CURRENT and CachingIterator::TOSTRING_USE_INNER may be given.

Throws a ValueError if flags contains more than one of CachingIterator::CALL_TOSTRING, CachingIterator::TOSTRING_USE_KEY, CachingIterator::TOSTRING_USE_CURRENT and CachingIterator::TOSTRING_USE_INNER.

Throws an InvalidArgumentException if CachingIterator::CALL_TOSTRING or CachingIterator::TOSTRING_USE_INNER is currently set and flags does not contain it, as these flags cannot be unset.

### Turning on the full cache

```php
<?php
$iterator = new CachingIterator(new ArrayIterator(['a', 'b', 'c']), 0);
$iterator->setFlags(CachingIterator::FULL_CACHE);

foreach ($iterator as $value) {
    // ...
}

var_dump($iterator->getCache());
?>

   
```
