## CachingIterator::valid

Check whether the current element is valid

```php
public boolCachingIterator::valid
```

Checks whether the current element is valid.

A CachingIterator has no current element until CachingIterator::rewind is called, which does automatically.

Returns `true` if the current element is valid, `false` otherwise.
